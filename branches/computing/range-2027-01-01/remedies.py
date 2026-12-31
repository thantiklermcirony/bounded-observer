"""Small reference implementations. See README for the tested contracts."""


def numpy_norm(x):
    """Real vector or flattened Frobenius norm, finite values."""
    import math
    import numpy as np
    a = np.asarray(x, dtype=np.float64)
    m = np.max(np.abs(a), initial=0.)
    if m == 0:
        return 0.
    return m * math.sqrt(np.sum((a/m)**2))


def scipy_t_zero(x):
    """Statistic and two-sided p only, finite nonconstant sample vs zero."""
    import numpy as np
    from scipy.stats import ttest_1samp
    a = np.asarray(x, dtype=np.float64)
    if a.ndim != 1 or a.size < 2 or not np.isfinite(a).all() or a.min() == a.max():
        raise ValueError("need a finite nonconstant vector of length >= 2")
    _, exponent = np.frexp(np.max(np.abs(a)))
    out = ttest_1samp(np.ldexp(a, -int(exponent)), 0.)
    return float(out.statistic), float(out.pvalue)


def torch_cosine_loss(a, b, target, margin=0.):
    """Mean cosine embedding loss for 2-D real batches, +/-1 targets."""
    import torch
    def unit(x):
        x = x.double()
        scale = x.abs().amax(-1, keepdim=True).clamp_min(1e-6).detach()
        z = x / scale
        return z / torch.sqrt(z.square().sum(-1, keepdim=True) + (1e-6 / scale)**2)
    c = (unit(a) * unit(b)).sum(-1)
    return torch.where(target == 1, 1-c, (c-margin).clamp_min(0)).mean()


def zaya_qk(layer, q, k):
    """Replacement for the tested Q/K normalization, preserving input epsilon."""
    import torch
    eps = torch.finfo(q.dtype).eps
    def scaled(x):
        u = x.double()
        return u * (layer.head_dim_scale / u.norm(dim=-1, keepdim=True).clamp_min(eps))
    return scaled(q).to(q.dtype), (scaled(k)*layer.temp.double()[None,None,:,None]).to(k.dtype)


def mlx_moments(x):
    """Mean and population variance over all elements of a finite FP16 array."""
    import mlx.core as mx
    z = x.astype(mx.float32)
    mu = mx.mean(z)
    return mu, mx.mean(mx.square(z-mu))


def tensorflow_clip(xs, radius):
    """Dense tensors. Return clipped list and original norm in float64."""
    import tensorflow as tf
    z = [tf.cast(x,tf.float64) for x in xs]
    clipped, norm = tf.clip_by_global_norm(z, tf.cast(radius,tf.float64))
    return [tf.cast(g,x.dtype) for g,x in zip(clipped,xs)], norm


def keras_unit(x, epsilon=1e-7):
    """Normalize last axis in float32 with a floor and a detached scale."""
    from keras import ops
    z = ops.cast(x, "float32")
    m = ops.stop_gradient(ops.maximum(ops.max(ops.abs(z),axis=-1,keepdims=True),epsilon))
    y = z/m
    h = ops.maximum(ops.sum(ops.square(y),axis=-1,keepdims=True),ops.square(epsilon/m))
    return ops.cast(y/ops.sqrt(h),x.dtype)


def jax_norm(x):
    """Full array L2 norm for nonzero real half-precision inputs, wider output."""
    import jax
    import jax.numpy as jnp
    z = x.astype(jnp.float32)
    peak = jnp.max(jnp.abs(z))
    m = jax.lax.stop_gradient(jnp.where(peak == 0,1.,peak))
    return m*jnp.sqrt(jnp.sum(jnp.square(z/m)))


def optax_clip(tree, radius=1.):
    """Finite dense FP16/FP32 pytree, positive finite float32 radius."""
    import jax
    import jax.numpy as jnp
    leaves, spec = jax.tree.flatten(tree)
    z = [x.astype(jnp.float32) for x in leaves]
    peak = jnp.max(jnp.stack([jnp.max(jnp.abs(x),initial=0.) for x in z]))
    m = jax.lax.stop_gradient(jnp.where(peak == 0,1.,peak))
    h = jnp.sqrt(jnp.where(peak == 0,1.,sum(jnp.sum((x/m)**2) for x in z)))
    r = jnp.asarray(radius,dtype=jnp.float32)
    # If r/m <= 1, apply the larger factor before the final division.
    # Small r uses the unit direction instead of a possibly tiny r/m.
    a = jnp.minimum(r,m) / m
    b = m / jnp.maximum(r,m)
    def apply(x, original):
        small = ((x/m)*jnp.minimum(r,1.))/h
        medium = (x*a)/h
        large = x / jnp.maximum(1.,b*h)
        y = jnp.where(r < m, jnp.where(r <= 1,small,medium), large)
        return y.astype(original.dtype)
    return jax.tree.unflatten(spec,[apply(x,o) for x,o in zip(z,leaves)])

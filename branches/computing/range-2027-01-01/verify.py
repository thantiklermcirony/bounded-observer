"""Run one backend group per process. Baselines are observations, never required to fail."""
import sys
import warnings
import numpy as np
import remedies as fix


def check(name, original, candidate, expected, rtol=2e-3):
    a, b = np.asarray(original,dtype=float), np.asarray(candidate,dtype=float)
    np.testing.assert_allclose(b, expected, atol=0, rtol=rtol)
    print(name, "baseline",a.ravel()[:4].tolist(),"reference repair",b.ravel()[:4].tolist())


def scientific():
    import scipy
    from scipy import stats
    import math
    print("NumPy",np.__version__,"SciPy",scipy.__version__)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore",RuntimeWarning)
        for e in (-700,0,700):
            u = 2.**e
            x = np.array([u,2*u])
            check("norm "+str(e), np.linalg.norm(x),fix.numpy_norm(x),math.hypot(*x),1e-14)
            t = stats.ttest_1samp(x,0.)
            check("t,p "+str(e),[t.statistic,t.pvalue],fix.scipy_t_zero(x),
                  [3.,2*math.atan(1/3)/math.pi],1e-14)
        for e in range(-1000,1001,10):
            x = np.ldexp([1.,2.],e)
            np.testing.assert_allclose(fix.numpy_norm(x),math.hypot(*x),rtol=1e-14)
            np.testing.assert_allclose(fix.scipy_t_zero(x),[3.,2*math.atan(1/3)/math.pi],rtol=1e-14)


def pytorch():
    import torch as t
    import transformers
    from types import SimpleNamespace
    from transformers.models.zaya.modeling_zaya import ZayaQKNorm
    print("torch",t.__version__,"transformers",transformers.__version__)
    for dtype,size,v in [(t.float16,256,1.),(t.bfloat16,4,2.**75),(t.float32,4,1.)]:
        a = t.full((1,size),v,dtype=dtype,requires_grad=True)
        target = t.ones(1)
        raw = t.nn.functional.cosine_embedding_loss(a,a,target)
        loss = fix.torch_cosine_loss(a,a,target)
        ref = 1.e-12/(size*v*v+1.e-12)
        np.testing.assert_allclose(loss.item(),ref,atol=1e-14)
        print("loss",dtype,raw.item(),"reference repair",loss.item())
        assert t.isfinite(t.autograd.grad(loss,a)[0]).all()
    a = t.randn(24,32,generator=t.Generator().manual_seed(143))
    y = t.tensor([1.,-1.]*12)
    t.testing.assert_close(fix.torch_cosine_loss(a,a.roll(1,0),y,.25),
                           t.nn.functional.cosine_embedding_loss(a.double(),a.roll(1,0).double(),y,.25))
    mod = ZayaQKNorm(SimpleNamespace(head_dim=2,num_key_value_heads=1)).half()
    with t.no_grad():
        mod.temp.fill_(1.)
        for v in [60000.,1.,0.]:
            x = t.full((1,1,1,2),v,dtype=t.float16)
            raw = mod(x,x)[1]
            q,k = fix.zaya_qk(mod,x,x)
            check("key "+str(v),raw,k,np.full(k.shape,float(v!=0)))
            t.testing.assert_close(q,k)


def tensor():
    import tensorflow as tf
    print("TensorFlow",tf.__version__)
    for v in (4.,0.,2.**-8):
        x = tf.fill((4096,),tf.constant(v,dtype=tf.float16))
        native, norm = tf.clip_by_global_norm([x],1.)
        clipped, wide = fix.tensorflow_clip([x],1.)
        check("global norm",norm,wide,v*64.)
        check("clipped",native[0],clipped[0],np.full(4096,min(v,1./64.)))
        assert np.all(tf.function(fix.tensorflow_clip)([x],1.)[0][0].numpy()==clipped[0].numpy())


def apple():
    import mlx.core as mx
    print("MLX",mx.__version__,mx.default_device())
    for n in (64,70000):
        for a in (np.ones(n,np.float16),np.array([1.,-1.]*(n//2),np.float16)):
            x = mx.array(a)
            check("moments "+str(n), [mx.mean(x).item(),mx.var(x).item()],
                  [t.item() for t in fix.mlx_moments(x)],[a.mean(dtype=float),a.var(dtype=float)])


def google():
    import jax
    import jax.numpy as jnp
    import optax
    import keras
    print("JAX",jax.__version__,"Optax",optax.__version__,"Keras",keras.__version__,keras.backend.backend())
    x = jnp.full((3,3),100.,jnp.float16)
    check("norm",jnp.linalg.norm(x),jax.jit(fix.jax_norm)(x),300.)
    check("gradient",jax.grad(jnp.linalg.norm)(x),jax.grad(fix.jax_norm)(x),np.full((3,3),1/3))
    for v in (0.,1.e-4,1.,60000.):
        x = jnp.full((1,2),v,jnp.float16)
        check("unit "+str(v),keras.ops.normalize(x),fix.keras_unit(x),
              np.full((1,2),float(v!=0)/np.sqrt(2)))
    for v,dtype in [(100.,jnp.float16),(1.,jnp.float32),(2.**85,jnp.float32),(0.,jnp.float32)]:
        tree = [jnp.array([3*v],dtype),jnp.array([4*v],dtype)]
        op = optax.clip_by_global_norm(1.)
        raw = op.update(tree,op.init(tree))[0]
        out = jax.jit(fix.optax_clip)(tree)
        check("clip "+str(v),raw,out,[[.6],[.8]] if v else [[0.],[0.]])
    x = jnp.array([2.**100,2.**-100],jnp.float32)
    naive = (x/x[0])*(2.**99)
    print("The following baseline is a manual normalize-then-rescale formula.")
    check("two scales",naive,fix.optax_clip([x],2.**99)[0],[2.**99,2.**-101],1e-6)
    for v in (0.,.01,100.):
        x = jnp.array([v,v],jnp.float32)
        g = jax.grad(lambda z: fix.optax_clip([z])[0].sum())(x)
        assert np.isfinite(g).all()


if __name__ == "__main__":
    dict(scientific=scientific,pytorch=pytorch,tensor=tensor,apple=apple,google=google)[sys.argv[1]]()

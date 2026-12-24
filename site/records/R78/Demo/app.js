(function () {
  'use strict';
  const byId = id => document.getElementById(id);
  const select = () => document.querySelector('input[name="scenario"]:checked').value;
  const faultInputs = [byId('thermal'), byId('drift')];
  const text = (id, message) => { byId(id).textContent = message; };

  function explain(x) {
    if (x.scenario === 'unit') {
      return ['The reference reads one.',
        'This is the clean case. Keep the same controls and select either double-gain model. The ordinary thermal and frame readings will stay exactly the same when both faults are applied.'];
    }
    if (!x.agree) {
      const missing = x.m === 1 ? 'thermal loss' : 'frame drift';
      const strong = x.m === 1 ? 'thermal difference' : 'frame phase';
      return ['One fault breaks the tie.',
        'Without the ' + missing + ', the ' + strong + ' reveals the double gain. The ordinary pair disagrees even before the extra controls. A disagreement alone cannot tell which meter to trust.'];
    }
    if (x.m === 1 && x.h === 0) {
      return ['Agreement at twice the gain.',
        'With both faults removed, every active reading implies two. The ordinary pair agrees again. Its cross ratio tests consistency at any gain, so a value of one need not mean unit gain.'];
    }
    if (x.scenario === 'signal') {
      return ['An exact tie survives.',
        'The current already lost half its strength before the swap. The counterrotation follows the selected site. Even turning on both controls leaves all four readings identical to the clean reference. Separating these models needs a measurement before the loss or an independent check of the local rotation.'];
    }
    if (x.count === 2) {
      return ['Two errors agree perfectly.',
        'The thermal pickup divides two by two. The frame error subtracts one from two. Both meters therefore report one. Park the pulse or swap the sensors to see which error each control removes.'];
    }
    if (x.count === 3) {
      return x.C !== null ?
        ['Parking reveals the difference.',
         'The common rotation cancels. The cosine drops from 0.769239 to 0.183457, exposing the double gain. Swap the sensors for a separate test of the thermal reading.'] :
        ['Swapping reveals the difference.',
         'Each sensor takes both roles. The swapped ratio falls from six to three, exposing the double gain. Park the pulse for a separate test of the frame reading.'];
    }
    return ['Both controls expose the error.',
      'The ordinary pair agrees at one. Parking cancels a shared rotation. Swapping cancels a loss tied to one sensor. Both controls now report two. Choose “Faults follow the signal” to see the limit of this test.'];
  }

  function render(resetFaults) {
    const scenario = select();
    const clean = scenario === 'unit';
    byId('adjust').disabled = clean;
    if (resetFaults) faultInputs.forEach(input => { input.checked = !clean; });
    text('help', clean ? 'The reference has no added faults.' :
      faultInputs.every(input => input.checked) ? 'Uncheck one fault to test the ordinary pair.' :
      'Restore both faults to hide the double gain.');
    const x = Calibration.calculate({
      scenario, thermal: byId('thermal').checked, drift: byId('drift').checked,
      park: byId('park').checked, swap: byId('swap').checked
    });
    const values = {
      D: 'D = ' + x.D.toFixed(3),
      P: 'P = ' + x.P.toFixed(6) + ' rad',
      C: x.C === null ? 'Pulse unparked' : 'C = ' + x.C.toFixed(6),
      Q: x.Q === null ? 'No swap' : 'Q(1) = ' + x.Q.toFixed(3)
    };
    for (const row of document.querySelectorAll('.test')) {
      const key = row.dataset.key;
      const active = x[key] !== null;
      row.classList.toggle('high', x.separates.includes(key));
      row.classList.toggle('disabled', !active);
      row.querySelector('.value').textContent = values[key];
      row.querySelector('.rate').textContent = active ? Math.round(x.implied[key]) + '×' : '—';
    }
    text('cross', x.cross.toFixed(3));
    text('agreement', x.agree ? 'Agree' : 'Disagree');
    byId('agreement').classList.toggle('warn', !x.agree);
    text('thermalEq', 't = ' + (x.m === 1 ? '1' : '½') + ' × ' + x.gain + ' = ' + x.implied.D);
    text('frameEq', 'f = ' + x.gain + ' − ' + x.h + ' = ' + Math.round(x.implied.P));
    text('tally', x.separates.length + ' of ' + x.count + ' readings differ from unit');
    const [verdict,reason] = explain(x);
    text('verdict', verdict);
    text('reason', reason);
  }

  document.querySelectorAll('input').forEach(el => {
    el.addEventListener('change', () => render(el.name === 'scenario'));
  });
  render(true);
  window.addEventListener('pageshow', event => { if (event.persisted) render(false); });
})();

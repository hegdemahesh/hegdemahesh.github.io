import React, { useId } from 'react';

export default function TechnoyanaLogo({
  height = 36,
  textColor = '#0f172a',
  className = '',
  decorative = false,
}) {
  const uid = useId().replace(/:/g, '');
  const glyphIds = Array.from({ length: 9 }, (_, index) => `${uid}-tg-${index}`);

  return (
    <div className={`technoyana-logo-wrap ${className}`.trim()}>
      <svg
        height={height}
        viewBox="0 0 342.44016 66.925781"
        version="1.2"
        id={`${uid}-technoyana-svg-logo`}
        style={{ height: `${height}px`, width: 'auto', display: 'block' }}
        {...(decorative
          ? { 'aria-hidden': 'true', focusable: 'false' }
          : { role: 'img', 'aria-label': 'Technoyana' })}
      >
        <defs>
          <g id={`${uid}-technoyana-glyphs`}>
            <symbol overflow="visible" id={glyphIds[0]}>
              <path
                style={{ stroke: 'none' }}
                d="M 0,0 H 33.015625 V -44.171875 H 0 Z M 16.5,-24.921875 5.28125,-41.015625 H 27.734375 Z M 18.484375,-22.09375 29.71875,-38.1875 V -6 Z M 5.28125,-3.15625 16.5,-19.25 27.734375,-3.15625 Z M 3.296875,-38.1875 14.53125,-22.09375 3.296875,-6 Z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[1]}>
              <path
                style={{ stroke: 'none' }}
                d="m 6.796875,0 h 3.234375 v -39.25 h 7.078125 v -2.90625 h -17.4375 V -39.25 h 7.125 z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[2]}>
              <path
                style={{ stroke: 'none' }}
                d="M 16.703125,-24.046875 H 6.671875 V -39.25 h 10.5625 v -2.90625 H 3.4375 V 0 h 14 l 0.453125,-2.84375 H 6.671875 v -18.359375 h 10.03125 z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[3]}>
              <path
                style={{ stroke: 'none' }}
                d="m 15.515625,-11.734375 v 1.390625 c 0,4.53125 -0.65625,8.078125 -4.75,8.078125 -3.828125,0 -5.09375,-3.21875 -5.09375,-8.46875 V -32.375 c 0,-4.296875 0.9375,-7.453125 4.890625,-7.453125 4.296875,0 4.75,3.609375 4.75,7.328125 v 1.515625 H 18.625 V -32.5 c 0,-5.296875 -1.125,-10.15625 -7.921875,-10.15625 -5.28125,0 -8.328125,3.34375 -8.328125,10.21875 v 21.578125 c 0,6.0625 1.0625,11.421875 8.328125,11.421875 7,0 8.109375,-5.234375 8.109375,-10.96875 v -1.328125 z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[4]}>
              <path
                style={{ stroke: 'none' }}
                d="m 3.4375,0 h 3.234375 v -21.203125 h 10.4375 V 0 h 3.234375 v -42.15625 h -3.234375 v 18.109375 H 6.671875 V -42.15625 H 3.4375 Z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[5]}>
              <path
                style={{ stroke: 'none' }}
                d="m 6.609375,0 v -17.421875 c 0,-7.625 -0.265625,-15.078125 -0.53125,-20.125 h 0.0625 C 7.265625,-33.125 13.859375,-9.84375 16.90625,0 h 3.890625 v -42.15625 h -3.09375 v 17.609375 c 0,6.8125 0.0625,12.75 0.328125,18.796875 H 17.890625 C 16.96875,-10.03125 10.234375,-33.0625 7.46875,-42.15625 H 3.4375 V 0 Z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[6]}>
              <path
                style={{ stroke: 'none' }}
                d="m 11.21875,-42.65625 c -6,0 -8.84375,3.84375 -8.84375,10.34375 v 22.28125 c 0,6.25 1.984375,10.59375 8.59375,10.59375 5.9375,0 8.90625,-3.65625 8.90625,-10.59375 V -32.375 c 0,-5.609375 -2.25,-10.28125 -8.65625,-10.28125 z m -0.125,2.828125 c 3.5,0 5.484375,2.34375 5.484375,7.640625 v 22.03125 c 0,5.859375 -1.984375,7.890625 -5.421875,7.890625 -3.296875,0 -5.484375,-2.03125 -5.484375,-7.640625 V -32.25 c 0,-5.296875 1.71875,-7.578125 5.421875,-7.578125 z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[7]}>
              <path
                style={{ stroke: 'none' }}
                d="m 11.296875,0 v -16.09375 c 0,-0.4375 0.0625,-0.75 0.125,-1.015625 l 8.0625,-25.046875 h -3.4375 c -2.25,7.703125 -5.421875,18.046875 -6.28125,21.515625 h -0.0625 C 8.984375,-24.046875 5.875,-33.953125 3.4375,-42.15625 H -0.125 l 8.046875,24.984375 c 0.0625,0.265625 0.140625,0.515625 0.140625,0.890625 V 0 Z m 0,0"
              />
            </symbol>
            <symbol overflow="visible" id={glyphIds[8]}>
              <path
                style={{ stroke: 'none' }}
                d="M 14.453125,-14.953125 17.109375,0 H 20.46875 L 12.8125,-42.15625 H 8.125 C 8.125,-42.15625 0.796875,0 0.796875,0 H 4.09375 l 2.4375,-14.953125 z M 7.0625,-17.796875 C 8.453125,-26.5 10.171875,-36.28125 10.359375,-39.375 H 10.5 c 0.328125,3.40625 1.578125,10.84375 3.5,21.578125 z m 0,0"
              />
            </symbol>
          </g>
        </defs>

        <g style={{ fill: textColor, fillOpacity: 1 }} transform="translate(-153.15161,-477.89844)">
          <use href={`#${glyphIds[1]}`} x="153.47974" y="531.93103" />
          <use href={`#${glyphIds[2]}`} x="183.7964" y="531.93103" />
          <use href={`#${glyphIds[3]}`} x="216.19318" y="531.93103" />
          <use href={`#${glyphIds[4]}`} x="249.75876" y="531.93103" />
          <use href={`#${glyphIds[5]}`} x="286.76477" y="531.93103" />
          <use href={`#${glyphIds[6]}`} x="324.29248" y="531.93103" />
          <use href={`#${glyphIds[7]}`} x="360.27493" y="531.93103" />
          <use href={`#${glyphIds[5]}`} x="437.60193" y="531.93103" />
          <use href={`#${glyphIds[8]}`} x="475.12302" y="531.93103" />
        </g>

        {/* Technoyana blue geometric triangle wing */}
        <path
          style={{ fill: '#0070ba', fillOpacity: 1, fillRule: 'nonzero', stroke: 'none' }}
          d="M 234.29761,48.55468 255.62183,0 282.84839,66.92578 253.9773,28.21484 Z"
        />
        {/* Technoyana cyan facet */}
        <path
          style={{ fill: '#38bdf8', fillOpacity: 1, fillRule: 'nonzero', stroke: 'none' }}
          d="m 253.64917,35.10156 9.1875,11.8125 -9.1875,-1.64063 -29.80078,20.01172 z"
        />
      </svg>
    </div>
  );
}

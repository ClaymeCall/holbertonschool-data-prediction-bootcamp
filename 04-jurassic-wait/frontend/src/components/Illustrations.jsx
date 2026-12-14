// Decorative inline SVGs (original drawings, see DESIGN.md section 8). All aria-hidden.

const REX =
  "M18 78L40 62L95 48L128 50Q150 52 160 78Q175 62 215 60Q270 56 310 82Q360 100 392 140L380 145Q330 125 295 130Q285 190 285 205L300 232L295 240L235 240L238 228L252 222L248 185Q235 165 215 160Q190 158 175 150L168 160L158 172L152 168L160 152L150 140Q128 135 110 118L80 112L40 108L22 98Z";

function Rex({ fill, transform }) {
  return (
    <g transform={transform}>
      <path d={REX} fill={fill} />
      <circle cx="85" cy="66" r="5" fill="#F2A81D" />
    </g>
  );
}

function Raptor({ transform }) {
  return (
    <g transform={transform} fill="#1B4A36" stroke="#1B4A36" strokeLinecap="round" strokeLinejoin="round">
      <ellipse cx="225" cy="112" rx="72" ry="32" transform="rotate(-8 225 112)" stroke="none" />
      <path d="M170 98C145 84 128 74 108 72" fill="none" strokeWidth="22" />
      <path d="M78 76Q88 62 118 66L120 82Q100 88 78 80Z" stroke="none" />
      <path d="M285 102C335 98 375 108 398 134" fill="none" strokeWidth="12" />
      <ellipse cx="235" cy="140" rx="24" ry="30" stroke="none" />
      <path d="M232 158L214 192L242 214M242 214L212 216" fill="none" strokeWidth="12" />
      <path d="M175 120L152 142" fill="none" strokeWidth="8" />
      <circle cx="104" cy="70" r="3.5" fill="#F2A81D" stroke="none" />
    </g>
  );
}

function Sauropod({ transform }) {
  return (
    <g transform={transform} fill="#1B4A36" stroke="#1B4A36" strokeLinecap="round" strokeLinejoin="round">
      <ellipse cx="250" cy="150" rx="92" ry="46" stroke="none" />
      <path d="M180 140C150 110 122 80 108 42" fill="none" strokeWidth="30" />
      <ellipse cx="94" cy="32" rx="24" ry="13" stroke="none" transform="rotate(-15 94 32)" />
      <path d="M335 138C372 148 392 168 398 196" fill="none" strokeWidth="18" />
      <path d="M200 170V226M240 175V230M285 175V230M320 165V222" fill="none" strokeWidth="26" />
      <circle cx="88" cy="29" r="3.5" fill="#F2A81D" stroke="none" />
    </g>
  );
}

const TUFT = "M40 128Q44 96 70 84M40 128Q56 100 88 98M40 128Q30 104 12 98";

export function Banner({ id }) {
  const common = {
    viewBox: "0 0 400 140",
    preserveAspectRatio: "xMidYMax slice",
    "aria-hidden": "true",
    className: "block h-[132px] w-full",
  };
  if (id === "t_rex_escape") {
    return (
      <svg {...common} style={{ background: "#DDE8D6" }}>
        <rect y="124" width="400" height="16" fill="#B9CDB0" />
        <path d={TUFT} fill="none" stroke="#1B4A36" strokeWidth="4" strokeLinecap="round" />
        <Rex fill="#1B4A36" transform="translate(170 22) scale(.46)" />
      </svg>
    );
  }
  if (id === "raptor_river") {
    return (
      <svg {...common} style={{ background: "#D3E6E3" }}>
        <Raptor transform="translate(110 14) scale(.5)" />
        <path
          d="M0 120q25-9 50 0t50 0t50 0t50 0t50 0t50 0t50 0t50 0V140H0Z"
          fill="#7FB5AE"
        />
      </svg>
    );
  }
  return (
    <svg {...common} style={{ background: "#EBE1C8" }}>
      <circle cx="60" cy="38" r="16" fill="#E8A317" />
      <rect y="124" width="400" height="16" fill="#D4C08C" />
      <Sauropod transform="translate(190 8) scale(.5)" />
    </svg>
  );
}

export function AttractionIcon({ id }) {
  const d = {
    t_rex_escape: "M8 5Q12 14 9 23M14 4Q18 14 15 24M20 5Q24 14 21 23",
    raptor_river: "M3 10q3.5-4 7 0t7 0t7 0M3 18q3.5-4 7 0t7 0t7 0",
    jurassic_safari: "M5 23C5 11 12 5 23 5C23 16 17 23 5 23ZM5 23L16 12",
  }[id];
  return (
    <svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="#10261B" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      <path d={d} />
    </svg>
  );
}

export function WeatherIcon({ weather }) {
  const cloud = (dy) => `M7 ${18 - dy}a4 4 0 0 1-.5-7.97A5.5 5.5 0 0 1 17 ${9.5 - dy}a4.25 4.25 0 0 1 .5 8.5H7z`;
  return (
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {weather === "Sunny" && (
        <>
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
        </>
      )}
      {weather === "Cloudy" && <path d={cloud(0)} />}
      {weather === "Rainy" && (
        <>
          <path d={cloud(4)} />
          <path d="M8 17l-1 3M12 17l-1 3M16 17l-1 3" />
        </>
      )}
      {weather === "Storm" && (
        <>
          <path d={cloud(4)} />
          <path d="M13 13l-3 4h4l-3 4" />
        </>
      )}
    </svg>
  );
}

export function LogoMark() {
  return (
    <svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true">
      <rect width="40" height="40" rx="10" fill="#F2A81D" />
      <path d="M13 11 Q17 20 14 30 M20 10 Q24 20 21 31 M27 11 Q31 20 28 30" fill="none" stroke="#0E2A1E" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
}

export function HeroScene() {
  return (
    <svg viewBox="0 0 460 150" aria-hidden="true" className="mt-8 w-full max-w-[460px]">
      <path d="M0 141H460" stroke="#2F5A45" strokeWidth="3" />
      <Rex fill="#1E4D38" transform="translate(48 16) scale(.5)" />
      <path d="M14 140Q16 112 34 102M14 140Q26 116 52 114M14 140Q8 120 0 112" fill="none" stroke="#2F5A45" strokeWidth="3" strokeLinecap="round" />
      {[[300, 134], [356, 130], [412, 134]].map(([x, y]) => (
        <path key={x} d={`M${x} ${y}l-6-10M${x} ${y}l6-10M${x} ${y}v-13`} fill="none" stroke="#2F5A45" strokeWidth="3" strokeLinecap="round" />
      ))}
    </svg>
  );
}

export function Frond() {
  const leaves = Array.from({ length: 13 }, (_, i) => ({ x: 20 + 22 * i, l: Math.max(6, 41 - 3 * i) }));
  return (
    <svg viewBox="0 0 380 300" aria-hidden="true" className="pointer-events-none absolute right-0 top-0 z-0 h-[300px] w-[380px]" fill="none" stroke="#17402D" strokeLinecap="round">
      <g transform="translate(370 -10) rotate(136)">
        <path d="M0 0H300" strokeWidth="5" />
        {leaves.map(({ x, l }) => (
          <path key={x} d={`M${x} 0L${x + 22} ${-l}M${x} 0L${x + 22} ${l}`} strokeWidth="6" />
        ))}
      </g>
    </svg>
  );
}

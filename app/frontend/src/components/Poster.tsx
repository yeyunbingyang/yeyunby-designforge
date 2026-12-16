import { Entry } from "../services/api";
import { brand, useLibrary } from "./library";
const lines = Array.from({ length: 44 }, (_, i) => i);
function Art({ slug }: { slug: string }) {
  if (slug === "linear.app")
    return (
      <svg viewBox="0 0 360 168" preserveAspectRatio="xMidYMid slice">
        <defs>
          <linearGradient id="silk" x2="85%" y2="40%">
            <stop stopColor="#373078" />
            <stop offset=".55" stopColor="#8875ff" />
            <stop offset=".8" stopColor="#e1e2ff" />
            <stop offset="1" stopColor="#7866ff" />
          </linearGradient>
        </defs>
        <g fill="none" stroke="url(#silk)" strokeWidth="1.25">
          {lines.map((i) => (
            <path
              key={i}
              d={`M${50 + i * 2} 195 C${170 + i * 3} ${120 - i} ${130 + i * 3} ${-50 + i * 6} 395 ${25 + i * 3}`}
            />
          ))}
        </g>
      </svg>
    );
  if (slug === "airbnb")
    return (
      <svg viewBox="0 0 360 168" preserveAspectRatio="xMidYMid slice">
        <defs>
          <linearGradient id="rose" x1="0" x2="1" y2="1">
            <stop stopColor="#fff0db" />
            <stop offset=".39" stopColor="#ff97a5" />
            <stop offset=".69" stopColor="#ff345c" />
            <stop offset="1" stopColor="#da0f49" />
          </linearGradient>
        </defs>
        <g transform="rotate(35 280 84)">
          {lines.slice(0, 23).map((i) => (
            <rect
              key={i}
              x={174 + i * 5}
              y={-17 + i * 2}
              width="127"
              height="218"
              rx="64"
              fill="url(#rose)"
              stroke="#fff"
              strokeOpacity=".33"
              strokeWidth="1.2"
            />
          ))}
        </g>
      </svg>
    );
  if (slug === "dell-1996")
    return (
      <svg viewBox="0 0 360 168" preserveAspectRatio="xMidYMid slice">
        <defs>
          <pattern
            id="grid"
            width="20"
            height="20"
            patternUnits="userSpaceOnUse"
          >
            <path d="M20 0H0V20" fill="none" stroke="#705400" opacity=".3" />
          </pattern>
        </defs>
        <rect width="360" height="168" fill="url(#grid)" />
        <g transform="rotate(-11 270 80)" stroke="#15151a" strokeWidth="3">
          <rect x="205" y="36" width="124" height="102" />
          <rect x="198" y="29" width="124" height="102" fill="#eee8d6" />
          <path fill="#7865ea" d="M198 29h124v21H198z" />
          <path d="M206 39h8m5 0h8m5 0h8" />
          <path d="M210 62h100v57H210z" fill="#9adace" />
          <path d="M210 119l39-38 24 22 13-14 24 30z" fill="#16866f" />
          <circle cx="288" cy="76" r="8" fill="#ff5d35" />
        </g>
        <path
          d="M283 85v65l15-15 13 25 12-6-13-25h22Z"
          fill="white"
          stroke="black"
          strokeWidth="4"
        />
      </svg>
    );
  return null;
}
export function Poster({ item }: { item: Entry }) {
  const { items } = useLibrary();
  const sys = items.find(
    (r) => r.kind === "design_system" && r.slug === item.slug,
  );
  return (
    <div aria-hidden className={"poster " + item.slug.replace(".", "-")}>
      <Art slug={item.slug} />
      <b>{sys ? brand(sys) : item.slug}</b>
    </div>
  );
}

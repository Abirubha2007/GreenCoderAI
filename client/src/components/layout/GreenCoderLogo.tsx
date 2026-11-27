/**
 * Green Coder AI logo components — Hexagon Tech brand identity.
 * Crisp rendering at any size with SVG and styled wordmark.
 */

interface IconProps {
  size?: number;
  className?: string;
}

/** Standalone hexagon </> icon */
export function HexIcon({ size = 32, className }: IconProps) {
  return (
    <img
      src="/greencoder-icon.svg"
      alt="Green Coder AI icon"
      width={size}
      height={size}
      className={className}
      draggable={false}
      style={{ display: 'block', flexShrink: 0 }}
    />
  );
}

interface LogoProps {
  /** Show full horizontal logo (icon + wordmark + tagline). */
  full?: boolean;
  /** Show icon + wordmark only (no tagline). Ignored when full=true. */
  wordmark?: boolean;
  iconSize?: number;
  className?: string;
}

/**
 * Primary Green Coder AI logo.
 *
 * Usage:
 *   <GreenCoderLogo />                      → icon only (32px)
 *   <GreenCoderLogo wordmark />             → icon + "Green Coder AI" text
 *   <GreenCoderLogo full />                 → full horizontal logo SVG
 */
export function GreenCoderLogo({ full = false, wordmark = false, iconSize = 32, className }: LogoProps) {
  if (full) {
    return (
      <img
        src="/greencoder-logo.svg"
        alt="Green Coder AI – Write · Run · Optimize · Verify"
        height={iconSize * 1.5}
        className={className}
        draggable={false}
        style={{ display: 'block' }}
      />
    );
  }

  if (wordmark) {
    return (
      <div
        className={className}
        style={{ display: 'flex', alignItems: 'center', gap: 10, textDecoration: 'none' }}
      >
        <HexIcon size={iconSize} />
        <span
          style={{
            fontSize: iconSize * 0.5625,
            fontWeight: 700,
            color: 'var(--color-heading)',
            whiteSpace: 'nowrap',
            lineHeight: 1,
            letterSpacing: '-0.02em',
          }}
        >
          <span style={{ color: 'var(--color-primary)' }}>Green</span> Coder{' '}
          <span style={{ color: 'var(--color-primary)' }}>AI</span>
        </span>
      </div>
    );
  }

  return <HexIcon size={iconSize} className={className} />;
}

export const ReCodeXLogo = GreenCoderLogo;

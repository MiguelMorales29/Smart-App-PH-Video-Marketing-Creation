import React, {useMemo} from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Physics, RigidBody, CuboidCollider} from '@react-three/rapier';

// Smart App PH colors from STYLE_GUIDE.md / SmartAppReel
const COLORS = {
  primary: '#0F766E',
  accent: '#F59E0B',
  background: '#0B1315',
  surface: '#132024',
  text: '#F8FAFC',
  muted: '#94A3B8',
};

const FONT_FAMILY =
  'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif';

interface CoinSpec {
  key: string;
  position: [number, number, number];
  rotation: [number, number, number];
  radius: number;
  thickness: number;
  color: string;
}

const CoinStackScene: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // Subtle deterministic camera orbit for visual depth
  const camX = interpolate(frame, [0, 150], [-0.45, 0.55], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  const coins = useMemo<CoinSpec[]>(
    () => [
      {key: 'c1', position: [-0.9, 3.6, 0.1], rotation: [0.3, 0.1, 0.2], radius: 0.42, thickness: 0.1, color: '#F59E0B'},
      {key: 'c2', position: [-0.1, 4.7, -0.2], rotation: [0.8, 0.4, 0.1], radius: 0.46, thickness: 0.11, color: '#FBBF24'},
      {key: 'c3', position: [0.75, 5.5, 0.25], rotation: [0.2, 0.9, 0.5], radius: 0.42, thickness: 0.1, color: '#F59E0B'},
      {key: 'c4', position: [-0.35, 6.4, 0.35], rotation: [1.1, 0.2, 0.4], radius: 0.48, thickness: 0.11, color: '#D97706'},
      {key: 'c5', position: [0.35, 7.2, -0.15], rotation: [0.5, 0.7, 0.9], radius: 0.44, thickness: 0.1, color: '#FBBF24'},
    ],
    [],
  );

  return (
    <>
      <color attach="background" args={[COLORS.background]} />
      <ambientLight intensity={0.65} />
      <directionalLight position={[4, 8, 5]} intensity={1.8} castShadow />
      <directionalLight position={[-4, 4, 2]} intensity={0.7} color="#5EEAD4" />

      <group position={[camX * 0.25, 0, 0]}>
        <Physics gravity={[0, -9.81, 0]} timeStep={1 / fps}>
          {/* Shop counter surface */}
          <RigidBody type="fixed" restitution={0.32} friction={0.65}>
            <mesh position={[0, -1.25, 0]} receiveShadow>
              <boxGeometry args={[6.4, 0.5, 3.6]} />
              <meshStandardMaterial color={COLORS.primary} roughness={0.45} metalness={0.12} />
            </mesh>
            <CuboidCollider args={[3.2, 0.25, 1.8]} position={[0, -1.25, 0]} />
          </RigidBody>

          {/* Subtle dark counter front lip */}
          <mesh position={[0, -1.65, 1.65]}>
            <boxGeometry args={[6.4, 0.35, 0.3]} />
            <meshStandardMaterial color={COLORS.surface} roughness={0.6} />
          </mesh>

          {/* Dropping peso coins */}
          {coins.map((coin) => (
            <RigidBody
              key={coin.key}
              position={coin.position}
              rotation={coin.rotation}
              colliders="hull"
              restitution={0.42}
              friction={0.5}
              linearDamping={0.15}
              angularDamping={0.2}
            >
              <mesh castShadow receiveShadow>
                <cylinderGeometry args={[coin.radius, coin.radius, coin.thickness, 32]} />
                <meshStandardMaterial
                  color={coin.color}
                  metalness={0.78}
                  roughness={0.22}
                />
              </mesh>
            </RigidBody>
          ))}
        </Physics>
      </group>
    </>
  );
};

export const CoinDrop3D: React.FC = () => {
  const {width, height} = useVideoConfig();
  const frame = useCurrentFrame();

  const titleOpacity = interpolate(frame, [0, 15], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.background,
        fontFamily: FONT_FAMILY,
        color: COLORS.text,
      }}
    >
      <ThreeCanvas
        width={width}
        height={height}
        shadows
        camera={{position: [0, 2.1, 8.2], fov: 42}}
      >
        <CoinStackScene />
      </ThreeCanvas>

      {/* Safe-zone top header */}
      <div
        style={{
          position: 'absolute',
          top: 120,
          left: 72,
          right: 72,
          opacity: titleOpacity,
        }}
      >
        <div
          style={{
            display: 'inline-block',
            padding: '10px 22px',
            borderRadius: 999,
            backgroundColor: COLORS.surface,
            border: `2px solid ${COLORS.primary}`,
            color: COLORS.accent,
            fontSize: 24,
            fontWeight: 700,
            marginBottom: 24,
          }}
        >
          React Three Rapier · 3D Test
        </div>
        <div
          style={{
            fontSize: 68,
            fontWeight: 900,
            lineHeight: 1.08,
            letterSpacing: '-0.03em',
          }}
        >
          Bawat piso, <span style={{color: COLORS.accent}}>tracked agad.</span>
        </div>
      </div>

      {/* Safe-zone bottom caption */}
      <div
        style={{
          position: 'absolute',
          left: 72,
          right: 72,
          bottom: 220,
          padding: '22px 30px',
          borderRadius: 24,
          backgroundColor: 'rgba(19, 32, 36, 0.92)',
          borderLeft: `8px solid ${COLORS.accent}`,
          fontSize: 30,
          fontWeight: 700,
        }}
      >
        3D physics drop test — preview in Remotion Studio, render on Linux cloud / Modal.
      </div>
    </AbsoluteFill>
  );
};


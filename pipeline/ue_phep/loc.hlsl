// Loc xoay bui the tich, cung cong thuc voi ban mau Cycles (loc.py). Don vi met, goc o chan loc. Cam: may quay, Pix: diem tren hop, Sau/Gan: do sau canh / do sau diem.
struct FLoc
{
	float T, H, R0, Rt, Tan, Goc;
	float2 Q(float2 e, float a) { float s, c; sincos(a, s, c); return float2(e.x * c - e.y * s, e.x * s + e.y * c); }
	float2 Tam(float z) { float k = saturate(z / H); float la = smoothstep(0, .25, k) * k * H * .075; return la * float2(sin(T * 1.15 + k * 3.1), cos(T * .95 + k * 2.6)); }
	float Bk(float k) { return R0 * (1 + .35 * exp(-14 * k)) + (Rt - R0) * pow(k, 1.55); }
	float Dac(Texture3D X, SamplerState S, float3 p, out float mau)
	{
		mau = .5;
		float k = saturate(p.z / H); float2 e = p.xy - Tam(p.z); float r = length(e) + 1e-3, R = Bk(k);
		bool than = r < R * 1.85 + .7 && p.z < H * 1.06, chan = p.z < 2.6 && r < R0 * 4 + 1.2;
		if (p.z < -.3 || !(than || chan)) return 0;
		float q = 1 / max(R, .3), D = 0, D2 = 0, soi = .5;
		if (than)
		{
			float2 a = Q(e, k * 5.5 - Goc), b = Q(e, k * 3.2 - Goc * 1.35 + 1.7), c = Q(e, k * 8.5 - Goc * 1.15);
			float to = X.SampleLevel(S, float3(a * q * 1.25, p.z * .42 - T * .6) / 8, 0).g;
			float Rr = R * (1 + (to - .5) * 1.15 * smoothstep(0, .3, k));
			float3 pb = float3(b, p.z * .8 - T * 1.3) * 1.05 / 8;
			float bong = X.SampleLevel(S, pb, 0).r * .82 + X.SampleLevel(S, pb * 5.3 + .37, 0).r * .18;
			soi = X.SampleLevel(S, float3(c * q * 1.9, p.z * 1.7 - T * 1.1) * 1.25 / 8, 0).r;
			float n = bong * .58 + soi * .42, u = (r - Rr) / (Rr * .30 + .28);
			float vo = exp(-max(u, 0) * max(u, 0)) * (1 - .45 * smoothstep(.6, 3, -u)) * smoothstep(1.04, .62, k + (to - .5) * .55);
			D = saturate((vo - .98 + (n - .5) * 3.1 + .34 - Tan * 1.05) * (1.9 - Tan * .9));
			float dai = sin(atan2(e.y, e.x) * 2 + k * 13 - Goc * 2) * .5 + .5, ub = (r - Rr * 1.28) / (Rr * .09 + .10);
			D += exp(-ub * ub) * pow(dai, 7) * saturate((soi - .40) * 4) * .32 * smoothstep(1, .7, k) * smoothstep(.03, .15, k) * (1 - Tan);
		}
		if (chan)
		{
			float3 d = float3(Q(e, r * .42 - Goc * .8), p.z * 1.1 - T * .9) * .8 / 8;
			float nd = X.SampleLevel(S, d, 0).r * .8 + X.SampleLevel(S, d * 5.1 + .2, 0).r * .2, cao = .35 + R0 * .75, rb = (r - R0 * 1.75) / (R0 * 1.15 + .3);
			float ch = exp(-rb * rb - p.z * p.z / (cao * cao));
			D2 = saturate((ch - .62 + (nd - .5) * 2.5 - Tan * .8) * 1.7) * smoothstep(0, .10, ch);
		}
		mau = saturate(k * .75 + (soi - .5) * 1.6 + .28 - D2 * .3);
		return (D * (3.2 - 1.7 * k) + D2 * 2.6) * smoothstep(6.5, 5.5, max(abs(p.x), abs(p.y)));
	}
};
FLoc F; F.T = Tg; F.H = Cao; F.R0 = Chan; F.Rt = Mieng; F.Tan = Tn; F.Goc = Tg * 3.4;
if (Mat > 0) return 0; // chi ve mat trong cua hop: may quay o trong loc van thay
float3 v = Pix - Cam; float xa = length(v); v /= xa;
float3 iv = 1 / (abs(v) < 1e-5 ? 1e-5 : v), a = (float3(-6.5, -6.5, -.6) - Cam) * iv, b = (float3(6.5, 6.5, 13) - Cam) * iv, lo = min(a, b), hi = max(a, b);
float t0 = max(0, max(lo.x, max(lo.y, lo.z))), t1 = min(min(hi.x, min(hi.y, hi.z)), xa * Sau / max(Gan, 1));
if (t1 <= t0) return 0;
float3 Ld = normalize(ResolvedView.AtmosphereLightDirection[0].xyz + float3(0, 0, 1e-4)); float3 Lc = ResolvedView.AtmosphereLightIlluminanceOnGroundPostTransmittance[0].rgb;
float sang = dot(Lc, .333); Lc = sang > .01 ? Lc / 3.14159 : float3(1.25, 1.05, .8); float muc = dot(Lc, .333);
float3 troi = muc * float3(.30, .33, .36);
const int B = 64; float dt = (t1 - t0) / B, t = t0 + dt * InterleavedGradientNoise(Parameters.SvPosition.xy, ResolvedView.StateFrameIndexMod8), con = 1; float3 C = 0;
for (int i = 0; i < B && con > .015; i++, t += dt)
{
	float3 p = Cam + v * t; float m, m2; float d = F.Dac(Nh, NhSampler, p, m) * Al;
	if (d < .004) continue;
	// bong do: doan duong trong than loc ve phia nang + mot mau gan de noi khoi
	float2 e = p.xy - F.Tam(p.z); float R = F.Bk(saturate(p.z / F.H)), k = saturate(p.z / F.H), g = dot(e, Ld.xy), s = max(0, -g + sqrt(max(0, g * g + R * R - dot(e, e))));
	float tau = min(s, 4) * .50 + F.Dac(Nh, NhSampler, p + Ld * .55, m2) * .95, nang = .80 * exp(-tau) + .20 * exp(-tau * .3);
	float3 mau = lerp(float3(.40, .235, .115), float3(.78, .56, .35), m) * lerp(1, Nhuom, .35); mau = lerp(mau, lerp(float3(.13, .105, .14), float3(.36, .31, .40), m), Dien);
	float w = 1 - exp(-d * dt * 1.5); C += con * w * mau * (Lc * nang * 1.05 + troi * lerp(.40, .85, k) + Dien * float3(.42, .22, 1) * muc * 9 * (SangA * exp(-dot(p - ChopA, p - ChopA) * .30) + SangB * exp(-dot(p - ChopB, p - ChopB) * .30))); con *= 1 - w;
}
return float4(C * Sang, 1 - con);

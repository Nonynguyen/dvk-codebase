// Sinh bởi Export/Audio/_nguon/tao_su_kien.py từ events.json và audio.json. Đừng sửa tay.
#define DVK_AUDIO_NAMES \
	{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_01") }, \
	{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_02") }, \
	{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_03") }, \
	{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_04") }, \
	{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_05") }, \
	{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_01") }, \
	{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_02") }, \
	{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_03") }, \
	{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_04") }, \
	{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_05") }, \
	{ TEXT("nen_song"), TEXT("AMB_SongBo_Loop") }, \
	{ TEXT("nen_gio"), TEXT("AMB_GioDong_Loop") }, \
	{ TEXT("nen_la"), TEXT("AMB_LaRung_Loop") }, \
	{ TEXT("nen_giot"), TEXT("AMB_GiotMua_Loop") }, \
	{ TEXT("buoc_dat"), TEXT("SFX_Buoc_DatAm_01") }, \
	{ TEXT("buoc_dat"), TEXT("SFX_Buoc_DatAm_02") }, \
	{ TEXT("buoc_dat"), TEXT("SFX_Buoc_DatAm_03") }, \
	{ TEXT("buoc_dat"), TEXT("SFX_Buoc_DatAm_04") }, \
	{ TEXT("buoc_dat"), TEXT("SFX_Buoc_DatAm_05") }, \
	{ TEXT("buoc_da"), TEXT("SFX_Buoc_Da_01") }, \
	{ TEXT("buoc_da"), TEXT("SFX_Buoc_Da_02") }, \
	{ TEXT("buoc_da"), TEXT("SFX_Buoc_Da_03") }, \
	{ TEXT("buoc_da"), TEXT("SFX_Buoc_Da_04") }, \
	{ TEXT("buoc_da"), TEXT("SFX_Buoc_Da_05") }, \
	{ TEXT("buoc_co"), TEXT("SFX_Buoc_Co_01") }, \
	{ TEXT("buoc_co"), TEXT("SFX_Buoc_Co_02") }, \
	{ TEXT("buoc_co"), TEXT("SFX_Buoc_Co_03") }, \
	{ TEXT("buoc_co"), TEXT("SFX_Buoc_Co_04") }, \
	{ TEXT("buoc_co"), TEXT("SFX_Buoc_Co_05") }, \
	{ TEXT("giap_xich"), TEXT("SFX_GiapXich_01") }, \
	{ TEXT("giap_xich"), TEXT("SFX_GiapXich_02") }, \
	{ TEXT("giap_xich"), TEXT("SFX_GiapXich_03") }, \
	{ TEXT("giap_xich"), TEXT("SFX_GiapXich_04") }, \
	{ TEXT("giap_xich"), TEXT("SFX_GiapXich_05") }, \
	{ TEXT("vay"), TEXT("SFX_Vay_01") }, \
	{ TEXT("vay"), TEXT("SFX_Vay_02") }, \
	{ TEXT("vay"), TEXT("SFX_Vay_03") }, \
	{ TEXT("kiem_vut_nhe"), TEXT("SFX_Kiem_VutNhe_01") }, \
	{ TEXT("kiem_vut_nhe"), TEXT("SFX_Kiem_VutNhe_02") }, \
	{ TEXT("kiem_vut_nhe"), TEXT("SFX_Kiem_VutNhe_03") }, \
	{ TEXT("kiem_vut_manh"), TEXT("SFX_Kiem_VutManh_01") }, \
	{ TEXT("kiem_vut_manh"), TEXT("SFX_Kiem_VutManh_02") }, \
	{ TEXT("kiem_chong"), TEXT("SFX_Kiem_ChongDat_01") }, \
	{ TEXT("kiem_nhac"), TEXT("SFX_Kiem_Nhac_01") }, \
	{ TEXT("nhay_len"), TEXT("SFX_NhayLen_01") }, \
	{ TEXT("nhay_len"), TEXT("SFX_NhayLen_02") }, \
	{ TEXT("cham_dat"), TEXT("SFX_ChamDat_01") }, \
	{ TEXT("cham_dat"), TEXT("SFX_ChamDat_02") },

// clip, nhóm, lúc gọi phát (s), lúc âm mạnh nhất (s), âm lượng, chỉ khi cả chân theo clip
static const FDVKCue GDVKCues[] = {
	{ TEXT("AS_IdleToWalk"), TEXT("buoc"), 0.2400f, 0.2400f, 0.33f, true },
	{ TEXT("AS_IdleToWalk"), TEXT("vay"), 0.1000f, 0.3000f, 0.40f, false },
	{ TEXT("AS_WalkToIdle"), TEXT("buoc"), 0.0000f, 0.0000f, 0.60f, true },
	{ TEXT("AS_WalkToIdle"), TEXT("buoc"), 0.5049f, 0.5049f, 0.80f, true },
	{ TEXT("AS_WalkToIdle"), TEXT("giap_xich"), 0.5383f, 0.5383f, 0.40f, true },
	{ TEXT("AS_Slash"), TEXT("buoc"), 0.2094f, 0.2094f, 0.40f, true },
	{ TEXT("AS_Slash"), TEXT("vay"), 0.2000f, 0.4000f, 0.70f, false },
	{ TEXT("AS_Slash"), TEXT("kiem_vut_nhe"), 0.3467f, 0.4667f, 1.00f, false },
	{ TEXT("AS_Slash"), TEXT("giap_xich"), 0.5667f, 0.5667f, 0.70f, false },
	{ TEXT("AS_Slash"), TEXT("buoc"), 1.0414f, 1.0414f, 0.72f, true },
	{ TEXT("AS_Slash"), TEXT("giap_xich"), 1.0747f, 1.0747f, 0.40f, true },
	{ TEXT("AS_SlashMove"), TEXT("buoc"), 0.1196f, 0.1196f, 0.61f, true },
	{ TEXT("AS_SlashMove"), TEXT("giap_xich"), 0.1529f, 0.1529f, 0.40f, true },
	{ TEXT("AS_SlashMove"), TEXT("vay"), 0.2000f, 0.4000f, 0.70f, false },
	{ TEXT("AS_SlashMove"), TEXT("kiem_vut_nhe"), 0.3467f, 0.4667f, 1.00f, false },
	{ TEXT("AS_SlashMove"), TEXT("giap_xich"), 0.5667f, 0.5667f, 0.70f, false },
	{ TEXT("AS_SlashHeavy"), TEXT("buoc"), 0.2504f, 0.2504f, 0.43f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("buoc"), 0.5361f, 0.5361f, 0.80f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("giap_xich"), 0.5694f, 0.5694f, 0.40f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("nhay_len"), 0.6500f, 0.6500f, 0.75f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("vay"), 1.0333f, 1.2333f, 0.90f, false },
	{ TEXT("AS_SlashHeavy"), TEXT("cham_dat"), 1.2500f, 1.2500f, 0.75f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("kiem_vut_manh"), 1.1300f, 1.3000f, 1.00f, false },
	{ TEXT("AS_SlashHeavy"), TEXT("giap_xich"), 1.3667f, 1.3667f, 0.90f, false },
	{ TEXT("AS_SlashHeavy"), TEXT("buoc"), 2.0610f, 2.0610f, 0.80f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("giap_xich"), 2.0944f, 2.0944f, 0.40f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("buoc"), 2.3234f, 2.3234f, 0.64f, true },
	{ TEXT("AS_SlashHeavy"), TEXT("giap_xich"), 2.3567f, 2.3567f, 0.40f, true },
	{ TEXT("AS_Jump"), TEXT("buoc"), 0.2218f, 0.2218f, 0.44f, true },
	{ TEXT("AS_Jump"), TEXT("buoc"), 0.4216f, 0.4216f, 0.44f, true },
	{ TEXT("AS_Jump"), TEXT("nhay_len"), 0.5000f, 0.5000f, 1.00f, true },
	{ TEXT("AS_Jump"), TEXT("cham_dat"), 1.0933f, 1.0933f, 1.00f, true },
	{ TEXT("AS_Jump"), TEXT("buoc"), 1.4867f, 1.4867f, 0.51f, true },
	{ TEXT("AS_Jump"), TEXT("giap_xich"), 1.5200f, 1.5200f, 0.40f, true },
	{ TEXT("AS_Jump"), TEXT("buoc"), 1.6907f, 1.6907f, 0.51f, true },
	{ TEXT("AS_Jump"), TEXT("giap_xich"), 1.7241f, 1.7241f, 0.40f, true },
	{ TEXT("AS_IdleToPlant"), TEXT("giap_xich"), 0.3000f, 0.3000f, 0.30f, false },
	{ TEXT("AS_IdleToPlant"), TEXT("buoc"), 0.3798f, 0.3798f, 0.39f, true },
	{ TEXT("AS_IdleToPlant"), TEXT("kiem_chong"), 0.5667f, 0.5667f, 1.00f, false },
	{ TEXT("AS_IdleToPlant"), TEXT("buoc"), 0.7397f, 0.7397f, 0.38f, true },
	{ TEXT("AS_PlantToIdle"), TEXT("kiem_nhac"), 0.2933f, 0.4333f, 1.00f, false },
	{ TEXT("AS_PlantToIdle"), TEXT("buoc"), 0.5069f, 0.5069f, 0.38f, true },
	{ TEXT("AS_PlantToIdle"), TEXT("giap_xich"), 0.7000f, 0.7000f, 0.30f, false },
	{ TEXT("AS_PlantToIdle"), TEXT("buoc"), 0.8580f, 0.8580f, 0.39f, true },
	{ TEXT("AS_Combo1"), TEXT("buoc"), 0.1771f, 0.1771f, 0.36f, true },
	{ TEXT("AS_Combo1"), TEXT("vay"), 0.1333f, 0.3333f, 0.70f, false },
	{ TEXT("AS_Combo1"), TEXT("kiem_vut_nhe"), 0.2800f, 0.4000f, 1.00f, false },
	{ TEXT("AS_Combo1"), TEXT("giap_xich"), 0.4667f, 0.4667f, 0.70f, false },
	{ TEXT("AS_Combo1"), TEXT("buoc"), 0.9772f, 0.9772f, 0.65f, true },
	{ TEXT("AS_Combo1"), TEXT("giap_xich"), 1.0106f, 1.0106f, 0.40f, true },
	{ TEXT("AS_Combo2"), TEXT("vay"), 0.0000f, 0.1663f, 0.90f, false },
	{ TEXT("AS_Combo2"), TEXT("kiem_vut_manh"), 0.0630f, 0.2330f, 1.00f, false },
	{ TEXT("AS_Combo2"), TEXT("buoc"), 0.2841f, 0.2841f, 0.68f, true },
	{ TEXT("AS_Combo2"), TEXT("giap_xich"), 0.3330f, 0.3330f, 0.90f, false },
	{ TEXT("AS_Combo2"), TEXT("buoc"), 0.4872f, 0.4872f, 0.57f, true },
	{ TEXT("AS_Combo2"), TEXT("giap_xich"), 0.5206f, 0.5206f, 0.40f, true },
	{ TEXT("AS_Combo2"), TEXT("buoc"), 0.8915f, 0.8915f, 0.66f, true },
	{ TEXT("AS_Combo2"), TEXT("giap_xich"), 0.9248f, 0.9248f, 0.40f, true },
	{ TEXT("AS_Combo2"), TEXT("buoc"), 1.1541f, 1.1541f, 0.58f, true },
	{ TEXT("AS_Combo2"), TEXT("giap_xich"), 1.1874f, 1.1874f, 0.40f, true },
	{ TEXT("AS_Combo3"), TEXT("vay"), 0.0663f, 0.2663f, 0.70f, false },
	{ TEXT("AS_Combo3"), TEXT("buoc"), 0.2891f, 0.2891f, 0.60f, true },
	{ TEXT("AS_Combo3"), TEXT("kiem_vut_nhe"), 0.2130f, 0.3330f, 1.00f, false },
	{ TEXT("AS_Combo3"), TEXT("giap_xich"), 0.4330f, 0.4330f, 0.70f, false },
	{ TEXT("AS_Combo3"), TEXT("buoc"), 0.9249f, 0.9249f, 0.60f, true },
	{ TEXT("AS_Combo3"), TEXT("giap_xich"), 0.9582f, 0.9582f, 0.40f, true },
	{ TEXT("AS_Combo3"), TEXT("buoc"), 1.1556f, 1.1556f, 0.56f, true },
	{ TEXT("AS_Combo3"), TEXT("giap_xich"), 1.1889f, 1.1889f, 0.40f, true },
	{ TEXT("AS_Combo4"), TEXT("vay"), 0.0003f, 0.2003f, 0.90f, false },
	{ TEXT("AS_Combo4"), TEXT("buoc"), 0.2269f, 0.2269f, 0.51f, true },
	{ TEXT("AS_Combo4"), TEXT("kiem_vut_manh"), 0.0970f, 0.2670f, 1.00f, false },
	{ TEXT("AS_Combo4"), TEXT("giap_xich"), 0.3670f, 0.3670f, 0.90f, false },
	{ TEXT("AS_Combo4"), TEXT("buoc"), 0.7586f, 0.7586f, 0.66f, true },
	{ TEXT("AS_Combo4"), TEXT("giap_xich"), 0.7920f, 0.7920f, 0.40f, true },
	{ TEXT("AS_Combo4"), TEXT("buoc"), 1.0248f, 1.0248f, 0.58f, true },
	{ TEXT("AS_Combo4"), TEXT("giap_xich"), 1.0581f, 1.0581f, 0.40f, true },
	{ TEXT("AS_Combo5"), TEXT("buoc"), 0.1619f, 0.1619f, 0.66f, true },
	{ TEXT("AS_Combo5"), TEXT("giap_xich"), 0.1952f, 0.1952f, 0.40f, true },
	{ TEXT("AS_Combo5"), TEXT("buoc"), 0.3274f, 0.3274f, 0.63f, true },
	{ TEXT("AS_Combo5"), TEXT("vay"), 0.1333f, 0.3333f, 0.90f, false },
	{ TEXT("AS_Combo5"), TEXT("giap_xich"), 0.3608f, 0.3608f, 0.40f, true },
	{ TEXT("AS_Combo5"), TEXT("kiem_vut_manh"), 0.2300f, 0.4000f, 1.00f, false },
	{ TEXT("AS_Combo5"), TEXT("giap_xich"), 0.5000f, 0.5000f, 0.90f, false },
	{ TEXT("AS_Combo5"), TEXT("buoc"), 0.7557f, 0.7557f, 0.80f, true },
	{ TEXT("AS_Combo5"), TEXT("giap_xich"), 0.7891f, 0.7891f, 0.40f, true },
	{ TEXT("AS_Combo5"), TEXT("buoc"), 1.0915f, 1.0915f, 0.58f, true },
	{ TEXT("AS_Combo5"), TEXT("giap_xich"), 1.1248f, 1.1248f, 0.40f, true },
	{ TEXT("AS_Light1"), TEXT("buoc"), 0.1877f, 0.1877f, 0.56f, true },
	{ TEXT("AS_Light1"), TEXT("vay"), 0.0003f, 0.2003f, 0.70f, false },
	{ TEXT("AS_Light1"), TEXT("giap_xich"), 0.2210f, 0.2210f, 0.40f, true },
	{ TEXT("AS_Light1"), TEXT("kiem_vut_nhe"), 0.1470f, 0.2670f, 1.00f, false },
	{ TEXT("AS_Light1"), TEXT("giap_xich"), 0.3670f, 0.3670f, 0.70f, false },
	{ TEXT("AS_Light1"), TEXT("buoc"), 0.9903f, 0.9903f, 0.67f, true },
	{ TEXT("AS_Light1"), TEXT("giap_xich"), 1.0237f, 1.0237f, 0.40f, true },
	{ TEXT("AS_Light2"), TEXT("vay"), 0.1003f, 0.3003f, 0.70f, false },
	{ TEXT("AS_Light2"), TEXT("buoc"), 0.3167f, 0.3167f, 0.80f, true },
	{ TEXT("AS_Light2"), TEXT("kiem_vut_nhe"), 0.2470f, 0.3670f, 1.00f, false },
	{ TEXT("AS_Light2"), TEXT("giap_xich"), 0.4667f, 0.4667f, 0.70f, false },
	{ TEXT("AS_Light2"), TEXT("buoc"), 0.9586f, 0.9586f, 0.54f, true },
	{ TEXT("AS_Light2"), TEXT("giap_xich"), 0.9920f, 0.9920f, 0.40f, true },
	{ TEXT("AS_Light2"), TEXT("buoc"), 1.2262f, 1.2262f, 0.66f, true },
	{ TEXT("AS_Light2"), TEXT("giap_xich"), 1.2596f, 1.2596f, 0.40f, true },
	{ TEXT("AS_Light3"), TEXT("buoc"), 0.2519f, 0.2519f, 0.60f, true },
	{ TEXT("AS_Light3"), TEXT("giap_xich"), 0.2852f, 0.2852f, 0.40f, true },
	{ TEXT("AS_Light3"), TEXT("vay"), 0.2333f, 0.4333f, 0.90f, false },
	{ TEXT("AS_Light3"), TEXT("buoc"), 0.4573f, 0.4573f, 0.53f, true },
	{ TEXT("AS_Light3"), TEXT("kiem_vut_manh"), 0.3300f, 0.5000f, 1.00f, false },
	{ TEXT("AS_Light3"), TEXT("giap_xich"), 0.5667f, 0.5667f, 0.90f, false },
	{ TEXT("AS_Light3"), TEXT("buoc"), 1.4253f, 1.4253f, 0.56f, true },
	{ TEXT("AS_Light3"), TEXT("giap_xich"), 1.4586f, 1.4586f, 0.40f, true },
	{ TEXT("AS_Light3"), TEXT("buoc"), 1.6877f, 1.6877f, 0.55f, true },
	{ TEXT("AS_Light3"), TEXT("giap_xich"), 1.7210f, 1.7210f, 0.40f, true },
	{ TEXT("AS_Light4"), TEXT("buoc"), 0.2244f, 0.2244f, 0.50f, true },
	{ TEXT("AS_Light4"), TEXT("giap_xich"), 0.2577f, 0.2577f, 0.40f, true },
	{ TEXT("AS_Light4"), TEXT("vay"), 0.2003f, 0.4003f, 0.90f, false },
	{ TEXT("AS_Light4"), TEXT("kiem_vut_manh"), 0.2970f, 0.4670f, 1.00f, false },
	{ TEXT("AS_Light4"), TEXT("buoc"), 0.4727f, 0.4727f, 0.56f, true },
	{ TEXT("AS_Light4"), TEXT("giap_xich"), 0.5670f, 0.5670f, 0.90f, false },
	{ TEXT("AS_Light4"), TEXT("buoc"), 1.1586f, 1.1586f, 0.55f, true },
	{ TEXT("AS_Light4"), TEXT("giap_xich"), 1.1920f, 1.1920f, 0.40f, true },
	{ TEXT("AS_Light4"), TEXT("buoc"), 1.4538f, 1.4538f, 0.55f, true },
	{ TEXT("AS_Light4"), TEXT("giap_xich"), 1.4872f, 1.4872f, 0.40f, true },
};

// x, y (cm), sóng, gió, lá, giọt, nền mặc định
static const FDVKZone GDVKZones[] = {
	{ -16200.f, -16800.f, { 0.99f, 0.58f, 0.62f, 0.74f }, TEXT("buoc_da") }, // P01
	{ -14600.f, -16200.f, { 0.91f, 0.36f, 0.91f, 0.94f }, TEXT("buoc_dat") }, // P02
	{ -14800.f, -13000.f, { 0.72f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P03
	{ -17200.f, -10600.f, { 0.80f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P04
	{ -16800.f, -8400.f, { 0.61f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P05
	{ -15200.f, -6400.f, { 0.31f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P06
	{ -13400.f, -5600.f, { 0.14f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P07
	{ -11000.f, -7000.f, { 0.09f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P08
	{ -9000.f, -6800.f, { 0.08f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P09
	{ -8000.f, -5200.f, { 0.08f, 0.30f, 1.00f, 1.00f }, TEXT("buoc_dat") }, // P10
	{ -8000.f, -3600.f, { 0.08f, 0.58f, 0.62f, 0.74f }, TEXT("buoc_dat") }, // P11
	{ -8800.f, -2000.f, { 0.08f, 0.58f, 0.62f, 0.74f }, TEXT("buoc_dat") }, // P12
	{ -8600.f, 1000.f, { 0.08f, 0.84f, 0.28f, 0.50f }, TEXT("buoc_co") }, // P13
	{ -7000.f, 2800.f, { 0.08f, 0.99f, 0.07f, 0.36f }, TEXT("buoc_co") }, // P14
	{ -5400.f, 2800.f, { 0.08f, 1.00f, 0.06f, 0.35f }, TEXT("buoc_co") }, // P15
	{ -4600.f, 1800.f, { 0.08f, 1.00f, 0.06f, 0.35f }, TEXT("buoc_co") }, // P16
	{ -4000.f, 0.f, { 0.08f, 1.00f, 0.06f, 0.35f }, TEXT("buoc_da") }, // P17
	{ -2600.f, 0.f, { 0.08f, 1.00f, 0.06f, 0.35f }, TEXT("buoc_da") }, // P18
};

# 🏥 `tw-med-db` (台灣醫療與健保開放大資料引擎)

歡迎使用 **`tw-med-db`** —— 專為台灣醫療健康、健保開放資料與國際醫學生醫標準 (HL7 FHIR, RxNorm, PubChem, WHO ATC, MIMIC-IV, MIMIC-IV-ED) 設計的大一統 SQLite / DuckDB 大資料引擎與統一 CLI 工具鏈。

| **最新版本**：**`v2.1.0`**（**Production-Ready**，母專案 GOV-300 雙向連鎖對接完成版）
| **部會代號**：**`GOV-A18`** (衛生福利部 MOHW，母大腦註冊別名: `mohw`, `med`)
| **子模組規模**：**23 大實體子模組 (國內 16 大垂直 DB + 國際 7 大 Gateway)**
| **核心資料庫主檔**：`db/med.db` (支援 `/Volumes/D2024/data/med-db-in/db/med.db`)
| **統一 CLI 入口**：`python scripts/med_cli.py --help` / `python scripts/med_cli.py status`

---

## 📖 快速上手與結構規範

1. **📙 大一統公開使用者手冊 (Book)**：參閱 [`book/00_toc.md`](book/00_toc.md) (含全書 6 大專章獨立導航)
2. **🇹🇼 美規資料落地台灣架構與指引**：參閱 [`LOCALIZATION_STRATEGY.md`](LOCALIZATION_STRATEGY.md)
3. **📖 人類 CLI 指令全手冊**：參閱 [`CLI_MANUAL.md`](CLI_MANUAL.md)
4. **📚 子模組專屬補充檔案規範 (Module Documentation)**：
   每個子模組目錄下均設有 `modules/mXX/docs/` 子目錄，專門存放該模組之領域知識規範、專業標準與臨床指引（例如 `modules/h55_mimic_iv_ed_db/docs/TRIAGE_CLASSIFICATION_SPEC.md` 即存放 MIMIC-IV-ED ESI 5 級急診傷檢分類標準）。

---

## 📊 23 大子模組與 4 大領域大類總覽 (23 Submodules & 4 Domain Pillars)

| 領域大類 (Pillars) | 代號 | 模組名稱與專屬 README | CLI 指令手冊 | 說明摘要與核心資料源 | 實體資料規模 / 快取 | 獨立測試狀態 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Pillar 1: 藥品安全** | **`H10` (原 M01)** | [`tw_drug_db`](modules/h10_tw_drug_db/README.md) | [CLI 手冊](modules/h10_tw_drug_db/CLI_MANUAL.md) | TFDA 藥物許可證與健保用藥價 | 66,453 筆 | 🟢 100% PASS |
| | **`H11` (原 M02)** | [`tw_ingredient_map_db`](modules/h11_tw_ingredient_map_db/README.md) | [CLI 手冊](modules/h11_tw_ingredient_map_db/CLI_MANUAL.md) | 西藥有效成分字典與主成分對照 | 7,713 筆 | 🟢 100% PASS |
| | **`H12` (原 M03)** | [`health_supp_db`](modules/h12_health_supp_db/README.md) | [CLI 手冊](modules/h12_health_supp_db/CLI_MANUAL.md) | TFDA 健康食品許可證 (小綠人標章) | 565 筆 | 🟢 100% PASS |
| | **`H13` (原 M04)** | [`drug_shortage_alert`](modules/h13_drug_shortage_alert/README.md) | [CLI 手冊](modules/h13_drug_shortage_alert/CLI_MANUAL.md) | TFDA 藥品回收與缺藥警訊通報 | 1,220 筆 | 🟢 100% PASS |
| **Pillar 2: 機構比價** | **`H20` (原 M05)** | [`tw_hospital_db`](modules/h20_tw_hospital_db/README.md) | [CLI 手冊](modules/h20_tw_hospital_db/CLI_MANUAL.md) | 健保特約醫事機構名冊與專科 | 520 筆 | 🟢 100% PASS |
| | **`H21` (原 M06)** | [`nhi_payment_db`](modules/h21_nhi_payment_db/README.md) | [CLI 手冊](modules/h21_nhi_payment_db/CLI_MANUAL.md) | 健保署給付規定與自費醫材比價 | 150 條文 | 🟢 100% PASS |
| | **`H22` (原 M07)** | [`nhi_procedure_db`](modules/h22_nhi_procedure_db/README.md) | [CLI 手冊](modules/h22_nhi_procedure_db/CLI_MANUAL.md) | 健保署醫療服務給付處置與手術碼 | 300 筆 | 🟢 100% PASS |
| | **`H30` (原 M08)** | [`rare_disease_db`](modules/h30_rare_disease_db/README.md) | [CLI 手冊](modules/h30_rare_disease_db/CLI_MANUAL.md) | 國健署罕見疾病與罕藥公告名冊 | 120 筆 | 🟢 100% PASS |
| **Pillar 3: 臨床法規** | **`H31` (原 M09)** | [`oncology_meta`](modules/h31_oncology_meta/README.md) | [CLI 手冊](modules/h31_oncology_meta/CLI_MANUAL.md) | ClinicalTrials 台灣臨床試驗與癌症標靶 | 200 筆 | 🟢 100% PASS |
| | **`H32` (原 M10)** | [`med_legal_db`](modules/h32_med_legal_db/README.md) | [CLI 手冊](modules/h32_med_legal_db/CLI_MANUAL.md) | 司法院醫療過失裁判與糾紛訴訟 | 1,243 筆 | 🟢 100% PASS |
| | **`H33` (原 M11)** | [`patient_journey_db`](modules/h33_patient_journey_db/README.md) | [CLI 手冊](modules/h33_patient_journey_db/CLI_MANUAL.md) | 癌症病患全程臨床照護與導航手冊 | 100 筆 | 🟢 100% PASS |
| | **`H40` (原 M12)** | [`med_lab_fhir_db`](modules/h40_med_lab_fhir_db/README.md) | [CLI 手冊](modules/h40_med_lab_fhir_db/CLI_MANUAL.md) | TW Core IG (FHIR) + LOINC 檢驗碼 | 500 筆 | 🟢 100% PASS |
| | **`H14` (原 M13)** | [`tw_med_device_db`](modules/h14_tw_med_device_db/README.md) | [CLI 手冊](modules/h14_tw_med_device_db/CLI_MANUAL.md) | 食藥署醫療器材許可證與說明書 | 200 筆 | 🟢 100% PASS |
| | **`H34` (原 M14)** | [`cdc_epidemic_db`](modules/h34_cdc_epidemic_db/README.md) | [CLI 手冊](modules/h34_cdc_epidemic_db/CLI_MANUAL.md) | 疾管署法定傳染病與疫苗接種據點 | 200 筆 | 🟢 100% PASS |
| | **`H35` (獨立庫 `ltc.db`)** | `h35_ltc_stats_db` | [CLI 手冊](modules/h35_ltc_stats_db/CLI_MANUAL.md) | 衛福部 1966 長照統計、健保居家醫療院所與 GIS 座標快取 | 7,723+ 筆 | 🟢 8/8 PASS |
| | **`H23` (原 M15)** | [`tw_nhird_db`](modules/h23_tw_nhird_db/README.md) | [CLI 手冊](modules/h23_tw_nhird_db/CLI_MANUAL.md) | 健保署點數申報範例與 NHIRD 抽樣歸人庫 Gateway | 100 筆 (4 表) | 🟢 100% PASS |
| | **`H41` (原 M16)** | [`tw_ehr_db`](modules/h41_tw_ehr_db/README.md) | [CLI 手冊](modules/h41_tw_ehr_db/CLI_MANUAL.md) | 衛福部 TW Core IG 臨床電子病歷 Gateway | 官方 FHIR JSON | 🟢 100% PASS |
| **Pillar 4: 國際標準** | **`H50` (原 M50)** | [`rxnorm_db`](modules/h50_rxnorm_db/README.md) | [CLI 手冊](modules/h50_rxnorm_db/CLI_MANUAL.md) | NLM RxNorm 美規 RxCUI 藥物概念快取 | 200 筆 | 🟢 100% PASS |
| | **`H51` (原 M51)** | [`clinical_trials_gov`](modules/h51_clinical_trials_gov/README.md) | [CLI 手冊](modules/h51_clinical_trials_gov/CLI_MANUAL.md) | NIH ClinicalTrials.gov 在台招募中試驗 | 200 筆 | 🟢 100% PASS |
| | **`H52` (原 M52)** | [`pubchem_db`](modules/h52_pubchem_db/README.md) | [CLI 手冊](modules/h52_pubchem_db/CLI_MANUAL.md) | PubChem 化學分子結構式與 InChIKey | 200 筆 | 🟢 100% PASS |
| | **`H53` (原 M53)** | [`who_atc_db`](modules/h53_who_atc_db/README.md) | [CLI 手冊](modules/h53_who_atc_db/CLI_MANUAL.md) | WHO 5 階 ATC 藥理分類樹與 DDD 劑量 | 200 筆 | 🟢 100% PASS |
| | **`H42` (原 M54)** | [`twcore_fhir_db`](modules/h42_twcore_fhir_db/README.md) | [CLI 手冊](modules/h42_twcore_fhir_db/CLI_MANUAL.md) | 衛福部 TW Core IG HL7 FHIR R4 Profiles | 200 筆 | 🟢 100% PASS |
| | **`H54` (原 M55)** | [`mimic_iv_db`](modules/h54_mimic_iv_db/README.md) | [CLI 手冊](modules/h54_mimic_iv_db/CLI_MANUAL.md) | MIT MIMIC-IV 美國重症 ICU 臨床 Gateway *(需自備全量資料 `MIMIC_IV_DATA_DIR`)* | 6.36 億筆 (31 表) | 🟢 100% PASS |
| | **`H55` (原 M56)** | [`mimic_iv_ed_db`](modules/h55_mimic_iv_ed_db/README.md) | [CLI 手冊](modules/h55_mimic_iv_ed_db/CLI_MANUAL.md) | BIDMC MIMIC-IV-ED 美國急診門診 Gateway *(需自備全量資料 `MIMIC_IV_ED_DATA_DIR`)* | 788.7 萬筆 (6 表) | 🟢 100% PASS |

> [!IMPORTANT]
> **PhysioNet 受控授權資料合規告示 (M55 / M56)**：
> `H54` (原 M55) (MIMIC-IV) 與 `H55` (原 M56) (MIMIC-IV-ED) 屬於 PhysioNet 受控存取資料 (Credentialed Health Data)，**本開源專案發行包絕對不附帶、亦不散佈其全量實體資料集**。
> 使用者需自行申請完備授權認證並下載資料後，透過環境變數 `export MIMIC_IV_DATA_DIR="/path/to/mimic-iv-2.1"` 與 `export MIMIC_IV_ED_DATA_DIR="/path/to/mimic-iv-ed-2.2"` 動態定錨存取。

---

## 🛠️ CLI 命令行快速指令 (CLI Quickstart)

```bash
# 1. 執行全系統健康診斷 Doctor Check (驗證全數 23 大子模組)
python src/cli/meddb_cli.py doctor --db db/med.db

# 2. 全域 FTS5 全文跨庫搜尋 (如檢索藥名 Tagrisso)
python src/cli/meddb_cli.py search Tagrisso --db db/med.db

# 3. 執行 H55 (M56) 急診檢傷大資料與 Top 10 主訴統計
python src/cli/meddb_cli.py h55 triage-stats

# 4. 執行 H54 (M55) 重症院內死亡率與並行共病統計
python src/cli/meddb_cli.py h54 mortality-risk "multiple myeloma"
python src/cli/meddb_cli.py h54 comorbidities "multiple myeloma" --limit 5
```

---

## 🤖 AI 協同與外銷接駁介面 (AI Interfaces - aiif)

本公開專案遵循 **PGS v3.2** 規格，專為外部 AI 代理人（如 `tw-hos-agent`、`sovereign-health-agent`）提供乾淨、零 Token 負擔的接駁規範，收錄於 [`aiif/`](aiif/)：

- 📘 [aiif/README.md](aiif/README.md)：四大支柱 23 大子模組功能全覽與接駁導航。
- 🚀 [aiif/prompt_for_api.md](aiif/prompt_for_api.md)：CLI / API 調用合約、指令全覽、Clean JSON 樣態與 Unix 管道範例（含最新 `h55 candidates`）。
- 🗄️ [aiif/prompt_for_db.md](aiif/prompt_for_db.md)：SQLite 四階路徑解析、唯讀掛載 (ATTACH) 語法與 182 張表字典。

---

## 📜 許可證 (License)
本專案發布採用 MIT Open Source License。

---
course: 電磁學（三）（中興大學物理系）
episode: 117
lecture: 電磁學（三）6-2 電磁波在導體中的傳播（再續）
date: 2021-11-01（YouTube 上傳日）
video: https://youtu.be/IVRR3ytWKlI
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1–§9.4.2（pp. 414–417，Eqs. 9.132–9.143，良導體磁能主導、雙參數極限辨析與向導體表面斜入射之 $\vec{\beta} \perp$ 界面證明）（PDF pp. 433–436）
---

# 第 117 集 · 電磁學（三）6-2：電磁波在導體中的傳播（再續）——群速度梯度勘誤、損耗相位角 $\tilde{\phi}$、良導體內磁能主導、$\left(\omega, \sigma_c\right)$ 雙極限辨析、向導體入射解開 $\vec{\alpha}$ 與 $\vec{\beta}$ 夾角之謎 [▶ 影片](https://youtu.be/IVRR3ytWKlI)

← 上一集：[116（電磁波在導體中的傳播（續））](116-em-waves-in-conductors-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[118（電磁波向導體入射）](118-em-wave-incident-on-conductor.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 117 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（52:53，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.1–§9.4.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（波包影片參考、高頻相對弱導電觀念、預告絕緣體複介電常數、雙參數極限敲腦袋）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集有多段安靜板書／學生提問空檔出現 whisper 幻覺字幕（`16:19–20:10`、`27:59–28:55`、`37:31–41:55` 出現「中文字幕提供」「法定人數不足」「詞曲 李宗盛」「中文字幕——YK」「感謝觀看」「教導師」等），正文略過。其餘聽錯：「群速度」→ 循速度、「波包」→ 播包、「絕對值」→ 绝对齐、「良導體極限」→ 量导体／两导体／粮导体极限、「倒數」→ 导数、「等效介電常數 $\tilde{\varepsilon}$」→ epsilon推头／Y推头／一步从推头、「損耗相位角 $\tilde{\phi}$」→ P眉毛／P推头／非推特、「$\arctan$」→ Arct-Tension／Arctangent、「假微觀」→ 假围观、「靜磁場」→ 禁磁场／近磁场、「絕緣介質」→ 绝缘戒指、「理想導體」→ 理想导体（注意非超導體）。

---

## 本集概要

1. **勘誤修正（第 116 集群速度梯度展開）**：更正上集將 $\nabla_{\vec{\alpha}}\omega$ 的 $y, z$ 分量誤寫成 $\frac{\partial}{\partial y}, \frac{\partial}{\partial z}$（應為 $\frac{\partial}{\partial\alpha_y}, \frac{\partial}{\partial\alpha_z}$），並確認良導體極限下群速率 $v_g = \left|\frac{\partial\omega}{\partial\alpha}\right|$ 遠小於光速 $c$，絕不超光速。
2. **等效複介電常數 $\tilde{\varepsilon}$ 的損耗相位角 $\tilde{\phi}$ 與「相對性」原則**：$\tan\tilde{\phi} = \frac{\sigma_c}{\omega\varepsilon}$（絕緣體 $\tilde{\phi} = 0$，良導體極限 $\tilde{\phi} \to 90^\circ$）；因 $\sigma_c$ 與 $\omega$ 永遠以比值 $\frac{\sigma_c}{\omega}$ 成對出現，對固定導體而言**高頻電磁波等價於進入導電性較差之介質、損耗較小**。
3. **良導體內部磁場振幅遠大於電場、電磁波能量以磁能為主**：在 $\theta = 0$ 良導體極限下 $\frac{\left|\vec{B}\right|}{\left|\vec{E}\right|} \approx \sqrt{\frac{\mu\sigma_c}{\omega}} \gg \sqrt{\mu\varepsilon}$，故磁能密度遠大於電能密度。
4. **深度辨析：$\left(\omega, \sigma_c\right)$ 二維參數空間中的「兩個不同極限」**：化解「良導體內衰減極劇烈（場幾乎進不去）」與「良導體內可有非零靜磁場」之表面矛盾——前者係**固定 $\omega > 0$、令 $\sigma_c \to \infty$**（理想導體極限），後者係**固定導體 $\sigma_c$、令 $\omega \to 0^+$**（靜場極限），兩條路徑在參數平面上走向不同區域！
5. **解開[第 115 集](115-em-waves-in-conductors-1.md)懸念：為何 $\vec{\alpha}$ 與 $\vec{\beta}$ 夾角為 $\theta$？** 追溯導體內的波源自外部絕緣介質向導體表面斜入射之折射波；套用界面連接條件對任意 $\left(x, y\right)$ 恆成立，嚴謹證得 **$\beta_x = \beta_y = 0$（衰減向量 $\vec{\beta}$ 必定垂直於導體表面）**，從而**$\vec{\alpha}$ 與 $\vec{\beta}$ 的夾角 $\theta$ 恰好就是導體表面折射定律的折射角**！

---

## 1. 上集（第 116 集）群速度梯度展開勘誤

[▶ 00:00](https://youtu.be/IVRR3ytWKlI?t=0)

- 講者感謝專心聽講的學生當場抓出上集兩處愚蠢筆誤：群速度（[推導詳見講者民國 107–108 年暑假《量子力學（三）》「波包」教學影片]）定義為 $\vec{v}_g = \nabla_{\vec{\alpha}}\omega$，其中的梯度是**對波向量分量 $\left(\alpha_x, \alpha_y, \alpha_z\right)$ 取偏微**，而非對空間座標 $\left(x, y, z\right)$ 取偏微：
  $$\nabla_{\vec{\alpha}}\omega = \frac{\partial\omega}{\partial\alpha_x}\vec{e}_x + \frac{\partial\omega}{\partial\alpha_y}\vec{e}_y + \frac{\partial\omega}{\partial\alpha_z}\vec{e}_z = \frac{\partial\omega}{\partial\alpha}\vec{e}_\alpha$$
- 嚴格而言，群速率須取絕對值 $v_g = \left|\frac{\partial\omega}{\partial\alpha}\right| = \left|\frac{\partial\alpha}{\partial\omega}\right|^{-1}$；在良導體極限下計算 $\frac{\partial\alpha}{\partial\omega}$ 並取倒數，可得群速率遠小於光速 $c$，絕不超光速。

---

## 2. 導體複介電常數 $\tilde{\varepsilon}$ 的損耗相位角 $\tilde{\phi}$ 與頻率相對性

[▶ 04:04](https://youtu.be/IVRR3ytWKlI?t=244)

回顧最簡單導體的等效複介電常數 $\tilde{\varepsilon} = \varepsilon + i\frac{\sigma_c}{\omega}$：

- **損耗相位角 $\tilde{\phi}$**（記為「$\phi$ 戴眉毛」，以區別電／磁場之間的相位差 $\phi$）[▶ 06:06](https://youtu.be/IVRR3ytWKlI?t=366)：
  $$\tilde{\phi} \equiv \arctan\left(\frac{\mathrm{Im}\left[\tilde{\varepsilon}\right]}{\mathrm{Re}\left[\tilde{\varepsilon}\right]}\right) = \arctan\left(\frac{\sigma_c}{\omega\varepsilon}\right)$$
  - $\tilde{\phi}$ 直接度量導體對電磁波造成的損耗程度（耗散源自導電電荷受電場做正功吸能，再經碰撞轉為焦耳／歐姆熱）；
  - 絕緣體（$\sigma_c = 0$）：$\tilde{\phi} = 0$，無損耗；
  - 良導體極限（$\frac{\sigma_c}{\omega\varepsilon} \gg 1$）：$\tilde{\phi} \to 90^\circ$。
- **「高頻 $\equiv$ 相對弱導電」之相對性原則** [▶ 07:40](https://youtu.be/IVRR3ytWKlI?t=460)：
  - 公式中 $\sigma_c$ 與 $\omega$ 永遠以比值 $\frac{\sigma_c}{\omega}$ 成對出現！
  - 因此對固定一塊導體（$\sigma_c$ 固定）而言，講者於本集口頭推論「高頻／超高頻電磁波等價於進入導電性較差的介質，損耗反而較小」。
  - **⚠️ 跨集重大勘誤（見[第 119 集](119-review-summary-and-corrections.md) `33:39–50:23` 推翻修正）**：講者於第 119 集明確收回上述推論！雖然 $\tilde{\varepsilon}$ 虛部僅含比值 $\frac{\sigma_c}{\omega}$，但衰減常數 $\beta$ 前方還額外乘了一個 $\omega$ 因子；對固定良導體實算超低頻與超高頻之 $\beta$ 後，**高頻電磁波的 $\beta$ 反而遠大於低頻、穿透深度更淺、衰減損耗更快**！
- 【口頭】**下週預告** [▶ 10:15](https://youtu.be/IVRR3ytWKlI?t=615)：在更細緻的假微觀極化模型中，其實**連絕緣介質的 $\tilde{\varepsilon}$ 也有虛部**！

---

## 3. 良導體內磁場振幅遠大於電場、能量以磁能為主

[▶ 11:17](https://youtu.be/IVRR3ytWKlI?t=677)

取最簡單情形 $\theta = 0$（$\vec{\alpha} \parallel \vec{\beta}$，均沿單位向量 $\vec{e}_\alpha$），檢視場強振幅比（振盪與衰減因子在分子分母消去）：
- 由 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0 = \frac{\alpha + i\beta}{\omega}\vec{e}_\alpha\times\vec{E}_0$ 與橫波條件 $\vec{e}_\alpha \perp \vec{E}_0$，取絕對值立得：
  $$\frac{\left|\vec{B}\right|}{\left|\vec{E}\right|} = \frac{\left|\vec{B}_0\right|}{\left|\vec{E}_0\right|} = \frac{\sqrt{\alpha^2 + \beta^2}}{\omega}$$
- 代入良導體極限 $\alpha \approx \beta \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$ [▶ 13:52](https://youtu.be/IVRR3ytWKlI?t=832)：
  $$\frac{\left|\vec{B}\right|}{\left|\vec{E}\right|} \approx \sqrt{\frac{\mu\sigma_c}{\omega}}$$
- **物理結論**（對應 Griffiths Prob. 9.21）：與真空／絕緣體（$\frac{\left|\vec{B}\right|}{\left|\vec{E}\right|} = \sqrt{\mu\varepsilon}$）相比，良導體中 $\frac{\sigma_c}{\omega\varepsilon} \gg 1$，故**磁場振幅遠大於電場振幅**（且兩者相位差約 $45^\circ$），從而磁能密度與電能密度之比：
  $$\frac{u_m}{u_e} = \frac{\frac{1}{2\mu}\left|\vec{B}\right|^2}{\frac{1}{2}\varepsilon\left|\vec{E}\right|^2} \approx \frac{\sigma_c}{\omega\varepsilon} \gg 1$$
  意即**良導體內部電磁波的能量絕大部分儲存在磁場中**！

---

## 4. 深度辨析：$\left(\omega, \sigma_c\right)$ 雙參數平面中的兩個不同極限

[▶ 20:49](https://youtu.be/IVRR3ytWKlI?t=1249)

講者刻意提出兩句表面上看似互相矛盾的話，來「敲學生腦袋」釐清觀念：
- **說法 A**：在良導體極限下 $\beta \approx \sqrt{\frac{\omega\mu\sigma_c}{2}}$ 很大（理想導體 $\sigma_c \to +\infty$ 時 $\beta \to +\infty$），電場與磁場衰減得極其劇烈、幾乎完全進不去！
- **說法 B**：然而在良導體內部，卻可以存在**不為零的靜磁場**（因 $\beta \propto \sqrt{\omega}$，當 $\omega \to 0^+$ 時 $\beta \to 0^+$，幾乎無衰減！）！

### 矛盾的徹底化解：誰固定、誰取極限？

[▶ 25:31](https://youtu.be/IVRR3ytWKlI?t=1531)–[▶ 36:41](https://youtu.be/IVRR3ytWKlI?t=2201)

此系統含有**兩個獨立可調參數**：電磁波角頻率 $\omega$ 與導體電導率 $\sigma_c$。雖然兩者常以 $\frac{\sigma_c}{\omega}$ 形式同時出現，但在二維參數平面 $\left(\omega, \sigma_c\right)$ 上，**取極限的路徑完全不同**：

| 路徑 | 固定參數 | 取極限參數 | 趨近之物理區域 | $\beta \approx \sqrt{\dfrac{\omega\mu\sigma_c}{2}}$ 行為 | 物理結果 |
|---|---|---|---|---|---|
| **黃線極限（理想導體）** | 固定角頻率 $\omega > 0$ | $\sigma_c \to +\infty$ | 理想導體（註：非超導體） | $\beta \to +\infty$ | 時變電場與磁場皆劇烈衰減至零 |
| **綠線極限（靜場極限）** | 固定良導體 $\sigma_c$（如銅、鋁） | $\omega \to 0^+$（至 $\omega = 0$） | 靜電／靜磁場 | $\beta \to 0^+$ | 幾乎無衰減，良導體內部可有非零靜磁場 |

兩條極限路徑抵達參數平面上**完全不同的區域**，物理性質自然截然不同，毫無矛盾！

---

## 5. 解開[第 115 集](115-em-waves-in-conductors-1.md)懸念：向導體表面入射與 $\vec{\beta} \perp$ 界面

[▶ 42:01](https://youtu.be/IVRR3ytWKlI?t=2521)

過去三節課懸而未決的核心疑問：導體內複波向量 $\vec{k}'' = \vec{\alpha} + i\vec{\beta}$ 中，實向量 $\vec{\alpha}$ 與 $\vec{\beta}$ 之間的夾角 $\theta$ 究竟由誰決定、為何取特定值？

### 5.1 追溯來源：由外部絕緣介質（含真空）向導體表面入射

- 介質 1（下方，$z < 0$）：絕緣介質（含真空，$\varepsilon_1$ 為實數）；
- 介質 2（上方，$z > 0$）：導體（電導率 $\sigma_c$，$\tilde{\varepsilon}_2$ 為複數）；
- 交界面取為 $z = 0$（$xy$ 平面），$+z$ 軸由絕緣介質指向導體，入射波為直線偏振單頻均勻平面行波。

### 5.2 套用切向電場連接條件證得 $\vec{\beta} \perp$ 界面

[▶ 44:40](https://youtu.be/IVRR3ytWKlI?t=2680)

將法拉第切向連接條件 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ 施於界面 $z = 0$（須對任意時刻 $t$ 與任意界面點 $\left(x, y\right)$ 皆成立）：
1. **任意時刻 $t$** $\implies$ 同頻條件 $\omega = \omega' = \omega''$，消去共同因子 $e^{-i\omega t}$；
2. **將 $z = 0$ 代入三列波之空間因子**（展開折射波 $\vec{k}'' = \vec{\alpha} + i\vec{\beta}$）[▶ 47:48](https://youtu.be/IVRR3ytWKlI?t=2868)：
   $$\vec{E}_{\text{入}0\parallel}\,e^{i\left(k_x x + k_y y\right)} + \vec{E}_{\text{反}0\parallel}\,e^{i\left(k'_x x + k'_y y\right)} = \vec{E}_{\text{折}0\parallel}\,e^{i\left(\alpha_x x + \alpha_y y\right)}\,e^{-\left(\beta_x x + \beta_y y\right)}$$
3. **關鍵對比**：左側兩項與右側第一項皆為純虛指數的**振盪因子**（實／虛部為 $\cos, \sin$），但右側多出一個實指數**衰減因子 $e^{-\left(\beta_x x + \beta_y y\right)}$**！
   - 因為界面上原點可任意平移，上式必須對**任意實數 $x, y$** 恆成立；若 $\beta_x$ 或 $\beta_y$ 非零，指數成長／衰減絕不可能與有界振盪函數在全平面匹配！
   - 故必有：
     $$\beta_x = 0 \quad \text{且} \quad \beta_y = 0 \implies \vec{\beta} = \beta\,\vec{e}_z \quad \text{（必定垂直於導體表面！）}$$
4. **懸念徹底解開** [▶ 51:03](https://youtu.be/IVRR3ytWKlI?t=3063)：
   - 衰減因子於 $z = 0$ 處恆為 $1$ 後，連接條件形式還原為兩絕緣介質間之相位匹配，實向量 $\vec{\alpha}$ 扮演折射波波向量的角色（方向即折射波傳播方向），而 $\vec{\beta}$ 必定沿界面法線 $+z$ 方向；
   - 因此，**$\vec{\alpha}$ 與 $\vec{\beta}$ 之間的夾角 $\theta$，恰好就是電磁波從外部向導體表面斜入射時的「折射角」**！

（下集第 118 集將續推電磁波向導體表面入射的折射定律與邊界行為。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」6-2 錄影逐字稿（whisper large-v3-turbo，52:53）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4.1–§9.4.2 整理。*

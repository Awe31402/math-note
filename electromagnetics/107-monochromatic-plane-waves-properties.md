---
course: 電磁學（三）（中興大學物理系）
episode: 107
lecture: 電磁學（三）3-1 無源區中的單頻平面電磁行波（續）
date: 2021-10-08（YouTube 上傳日）
video: https://youtu.be/QY4mVTmTXGA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.2.2–§9.2.3（pp. 395–400，Eqs. 9.47–9.63，單頻平面波基本性質、能流／能量密度／動量密度與單週期時間平均）與 §9.1.4 偏振引子（PDF pp. 414–419, 410–412）
---

# 第 107 集 · 電磁學（三）3-1：無源區中的單頻平面電磁行波（續）——絕對與相對相位角、坡印亭向量與非線性乘法禁區、單週期時間平均複數公式、複數向量分量相位差與偏振引子 [▶ 影片](https://youtu.be/QY4mVTmTXGA)

← 上一集：[106（無源區中的單頻平面電磁行波）](106-monochromatic-plane-waves-in-source-free-region.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[108（電磁波的偏振）](108-polarization-of-em-waves.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 107 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06` 與第 106 集 `35:25` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（44:15，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.2.2–§9.2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（時間原點平移、系綜平均與時間平均記號區隔、自我細緻修正）
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「無源區」→ 无缘区／无元区、「單頻均勻平面電磁行波」→ 单频均匀平面电磁型波、「$\vec{e}_\xi$」→ E可C／E个C／E克C、「實部」→ 十步／10步、「複數值」→ 负数值、「相對相位角／絕對相位角」→ 相对上位角／绝对向位角、「相速率／群速率」→ 上速率／像素率／群速率、「坡印亭向量」→ 破疫情销量／颇一亭相量／波音频向量／通音频向量／通一屏向量、「乘法」→ 惩罚、「外積」→ 外籍／外机、「簡諧振盪」→ 剪辑震荡／减歇震荡／减辐震荡、「共軛複數」→ 共二复数／公文复数、「系綜平均」→ 细终平均／系终平均、「$\varepsilon_0, \varepsilon$」→ Y0／Y、「折射率 $n$」→ 折射率小N、「偏振」→ 偏正／偏证、「圓偏振／橢圓偏振」→ 原偏正／妥原偏正。

---

## 本集概要

本集為無源區單頻均勻平面電磁行波（[第 106 集](106-monochromatic-plane-waves-in-source-free-region.md)）收尾並銜接偏振主題：
1. **絕對相位角 vs. 相對相位角**：說明真空（與簡單絕緣介質）中波向量 $\vec{k}$ 為實向量，故 $\vec{E}_0$ 與 $\vec{B}_0$ 同相位（無相對相位角）；而共同的**絕對相位角無物理意義**（平移時間原點即可吸收），真正具物理意義的是**相對相位角**。
2. **六大基本性質與「非線性運算禁區」**：總結橫波右手系、相速度 $\vec{v}_p = c\vec{e}_\xi$、$\left|\vec{E}\right| = c\left|\vec{B}\right|$，並嚴厲警告計算二次量（$\vec{S}, u_{\mathrm{EM}}, \vec{g}_{\mathrm{EM}}, \overleftrightarrow{T}$）屬非線性乘法，**絕不可先乘再取實部**，必須先取實部得物理場再相乘。
3. **唯一例外：單頻簡諧之「單週期時間平均」複數公式**：引入頂橫線 $\overline{F}$ 代表單週期時間平均（保留 $\langle\cdot\rangle$ 給系綜平均），證明在「時間依賴為 $e^{-i\omega t}$」且「取單週期平均」兩項前提同時具備時，可用 $\overline{\mathrm{Re}\left[Z_1\right]\mathrm{Re}\left[Z_2\right]} = \frac{1}{2}\mathrm{Re}\left[Z_1 Z_2^*\right]$ 直接以複數場算出 $\overline{\vec{S}}$ 與 $\overline{u_{\mathrm{EM}}}$（切記多乘因子 $\frac{1}{2}$ 並對其一取共軛）。
4. **推廣至簡單絕緣介質（習題）**與**細緻修正（偏振引子）**：指出 $\vec{E}_0$ 自身在橫向平面內的兩個分量之間也可能存在相對相位角，正式定義電磁波的**偏振＝電場的方向**，預告直線、圓、橢圓（左／右旋）偏振。

---

## 1. 複習單頻平面行波解與絕對／相對相位角

[▶ 00:00](https://youtu.be/QY4mVTmTXGA?t=0)

在廣大真空背景無源區中，單頻均勻平面電磁行波的複數表示解為：
$$\vec{E}\left(\vec{r}, t\right) = \vec{E}_0 e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}, \qquad \vec{B}\left(\vec{r}, t\right) = \vec{B}_0 e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}$$
- 波向量 $\vec{k} = k\vec{e}_\xi$，大小 $k = \omega\sqrt{\varepsilon_0\mu_0} = \frac{\omega}{c} > 0$（正實數，故 $\vec{k}$ 為**實數值向量**）；
- 橫波條件：$\vec{k}\cdot\vec{E}_0 = 0$；法拉第定律關係：$\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0 \implies \vec{k}\cdot\vec{B}_0 = 0$，且 $\left|\vec{E}_0\right| = c\left|\vec{B}_0\right|$（SI 制中電場與磁場之量綱比為速度）。

### 絕對相位角 vs. 相對相位角

[▶ 03:11](https://youtu.be/QY4mVTmTXGA?t=191)

若先暫將複常向量 $\vec{E}_0, \vec{B}_0$ 各自抽出相位因子 $e^{i\delta_1}$ 與 $e^{i\delta_2} = e^{i\delta_1}e^{i\left(\delta_2 - \delta_1\right)}$：
- **相對相位角（$\delta_2 - \delta_1$）**：決定電場與磁場振盪的相位差，具真實物理意義。
  - 在真空與簡單絕緣介質中，因 $\vec{k}$ 為實數向量，由 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 知 $\vec{E}_0$ 與 $\vec{B}_0$ **同相位（$\delta_2 - \delta_1 = 0$）**；
  - 預告：日後電磁波在**導體**中傳播時，$\vec{k}$ 將為複數向量，屆時電與磁之間就會出現非零相對相位角！
- **絕對相位角（共同的 $\delta_1$）無物理意義** [▶ 05:49](https://youtu.be/QY4mVTmTXGA?t=349)：取實部後物理場相位為 $\vec{k}\cdot\vec{r} - \omega t + \delta_1$；只要在時間軸上將原點 $t = 0$ 平移一恰當量，即可把共同的 $\delta_1$ 完全吸收掉！

---

## 2. 六大基本性質與「非線性乘法」大忌

[▶ 07:53](https://youtu.be/QY4mVTmTXGA?t=473)

1. **橫波與右手系**：$\left(\vec{k}, \vec{E}_0, \vec{B}_0\right)$ 兩兩正交且依序構成右手直角座標系。
2. **相速率與相速度**：因是單頻波，僅有**相速率（phase velocity）**可言（無群速率），$v_p = \frac{\omega}{k} = c$；含方向之相速度為 $\vec{v}_p = c\vec{e}_\xi = c\hat{k}$。
3. **場強比例**：物理場滿足 $\left|\vec{E}\right| = c\left|\vec{B}\right|$。
4. **坡印亭向量 $\vec{S}$** [▶ 09:53](https://youtu.be/QY4mVTmTXGA?t=593)（公布上週習題答案）：
   - **重大警告（非線性運算不可直接套複數法！）**：對於兩複數 $z_1 = x_1 + i y_1,\; z_2 = x_2 + i y_2$，
     $$\mathrm{Re}\left[z_1\right]\mathrm{Re}\left[z_2\right] = x_1 x_2 \;\neq\; \mathrm{Re}\left[z_1 z_2\right] = x_1 x_2 - y_1 y_2$$
     向量外積與內積本質上都是**乘法（非線性運算）**，因此**嚴禁寫成 $\frac{1}{\mu_0}\mathrm{Re}\left[\vec{E}\times\vec{B}\right]$**！
   - **正確算法（先取實部，再相乘）**：選定時間原點吸收共同絕對相位角（先假設 $\vec{E}_0, \vec{B}_0$ 為實常向量），代入 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 與 $k = \frac{\omega}{c}$：
     $$\vec{S} = \frac{1}{\mu_0}\mathrm{Re}\left[\vec{E}\right]\times\mathrm{Re}\left[\vec{B}\right] = \frac{1}{\mu_0 c}\left|\vec{E}_0\right|^2\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right)\vec{e}_\xi = c\varepsilon_0\left|\vec{E}_0\right|^2\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right)\vec{e}_\xi$$
   - 因因子 $\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right) \in \left[0, 1\right]$ 恆非負，$\vec{S}$ 的方向**始終指向 $+\vec{e}_\xi$（波傳播方向）**，不似 $\cos$ 在正負間反覆翻轉，僅強度在 $0$ 與最大值間振盪。
5. **能量密度 $u_{\mathrm{EM}}$** [▶ 14:37](https://youtu.be/QY4mVTmTXGA?t=877)：同樣因內積為非線性運算，**不可寫成 $\mathrm{Re}\left[\vec{E}\cdot\vec{E}\right]$**，必須先取實部再平方，代入 $\left|\vec{B}_0\right| = \frac{\left|\vec{E}_0\right|}{c}$ 與 $c = \frac{1}{\sqrt{\varepsilon_0\mu_0}}$：
   $$u_{\mathrm{EM}} = \frac{1}{2}\left(\varepsilon_0\left|\mathrm{Re}\left[\vec{E}\right]\right|^2 + \frac{1}{\mu_0}\left|\mathrm{Re}\left[\vec{B}\right]\right|^2\right) = \varepsilon_0\left|\vec{E}_0\right|^2\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right)$$
   精確滿足 $\vec{S} = u_{\mathrm{EM}}\,c\,\vec{e}_\xi$。
6. **動量密度 $\vec{g}_{\mathrm{EM}}$** [▶ 16:42](https://youtu.be/QY4mVTmTXGA?t=1002)：同樣先取實部再作外積：
   $$\vec{g}_{\mathrm{EM}} = \varepsilon_0\,\mathrm{Re}\left[\vec{E}\right]\times\mathrm{Re}\left[\vec{B}\right] = \frac{\varepsilon_0}{c}\left|\vec{E}_0\right|^2\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right)\vec{e}_\xi$$
   精確滿足 $u_{\mathrm{EM}} = c\left|\vec{g}_{\mathrm{EM}}\right|$ 與 $\vec{S} = c^2\vec{g}_{\mathrm{EM}}$。
   - （課堂留思：動量流密度二階張量 $\overleftrightarrow{T}$ 應如何正確計算？）

---

## 3. 唯一例外：簡諧振盪之「單週期時間平均」複數公式

[▶ 19:46](https://youtu.be/QY4mVTmTXGA?t=1186)

### 3.1 單週期時間平均的定義與記號約定

- 【口頭】講者約定以**頂橫線 $\overline{F}$** 代表單週期時間平均，將尖括號 $\langle\cdot\rangle$ 保留給統計物理的**系綜平均** [▶ 23:48](https://youtu.be/QY4mVTmTXGA?t=1428)。
- 對週期為 $T = \frac{2\pi}{\omega}$ 之週期函數 $F\left(t\right)$（起點 $t_0$ 任選）：
  $$\overline{F} \equiv \frac{1}{T}\int_{t_0}^{t_0 + T} F\left(t\right)dt$$

### 3.2 複數乘積時間平均公式（兩項前提缺一不可！）

當且僅當同時滿足以下**兩項嚴格前提**：
1. 兩複數場時間依賴均為同頻簡諧振盪：$Z_1\left(\vec{r}, t\right) = Z_{10}\left(\vec{r}\right)e^{-i\omega t}$、$Z_2\left(\vec{r}, t\right) = Z_{20}\left(\vec{r}\right)e^{-i\omega t}$；
2. 所求為**一個週期內的時間平均**；

則二次乘積的時間平均可用下列複數法直接計算（**其一取共軛複數，且切記乘上 $\frac{1}{2}$ 因子，最後取實部**）：
$$\overline{\mathrm{Re}\left[Z_1\right]\,\mathrm{Re}\left[Z_2\right]} = \frac{1}{2}\mathrm{Re}\left[Z_1 Z_2^*\right] = \frac{1}{2}\mathrm{Re}\left[Z_1^* Z_2\right]$$

### 3.3 驗證與應用於 $\overline{\vec{S}}$、$\overline{u_{\mathrm{EM}}}$、$\overline{\vec{g}_{\mathrm{EM}}}$

[▶ 24:51](https://youtu.be/QY4mVTmTXGA?t=1491)

- 直接對上節實數結果中的 $\cos^2\left(\vec{k}\cdot\vec{r} - \omega t\right)$ 積一週期 $T = \frac{2\pi}{\omega}$，可得平均值恰好為 $\frac{1}{2}$；
- 代入上述複數時間平均公式，所得結果與規規矩矩積分完全一致（**跨集勘誤註**：講者於[第 110 集](110-reflection-refraction-perpendicular-polarization.md)開場更正本集約 `25:45–34:00` 兩處板書筆誤——原板書 $\overline{\vec{S}}$ 末式漏寫 $\frac{1}{2}$，且 $\overline{u_{\mathrm{EM}}}$ 誤抄成含向量與多出 $c$；下列二式已為更正後之正確結果）：
  $$\overline{\vec{S}} = \frac{1}{2\mu_0}\mathrm{Re}\left[\vec{E}\times\vec{B}^*\right] = \frac{1}{2}c\varepsilon_0\left|\vec{E}_0\right|^2\vec{e}_\xi$$
  $$\overline{u_{\mathrm{EM}}} = \frac{1}{4}\mathrm{Re}\left[\varepsilon_0\vec{E}\cdot\vec{E}^* + \frac{1}{\mu_0}\vec{B}\cdot\vec{B}^*\right] = \frac{1}{2}\varepsilon_0\left|\vec{E}_0\right|^2$$
  （動量密度之單週期時間平均 $\overline{\vec{g}_{\mathrm{EM}}}$ 留給學生自行練習。）

---

## 4. 課後習題：推廣至無自由源之簡單絕緣介質

[▶ 32:06](https://youtu.be/QY4mVTmTXGA?t=1926)

請將整套流程（波動方程 $\to$ 亥姆霍茲方程 $\to$ 拆解求解 $\to$ 六大基本性質）在「廣大無自由源之**線性、均勻、各向同性簡單絕緣介質**」中重做一遍，並檢驗最終結果是否恰為真空結果替換 $\varepsilon_0 \to \varepsilon,\; \mu_0 \to \mu$：
- 因係絕緣介質，$\varepsilon, \mu$ 皆為實數純常數（不像導體 $\varepsilon$ 具虛部），故 $\vec{k}$ 仍為實向量、$\vec{E}_0$ 與 $\vec{B}_0$ 仍無相對相位角；
- 相速率改為：
  $$v_p = \frac{1}{\sqrt{\varepsilon\mu}} = \frac{c}{n}$$
  其中 $n = \sqrt{\varepsilon_r\mu_r}$ 即為該絕緣介質之**折射率（refractive index）**。

---

## 5. 細緻修正與下一子題引子：複數常向量分量相位差與偏振

[▶ 34:44](https://youtu.be/QY4mVTmTXGA?t=2084)

- 【口頭】**對開場粗糙解說的細緻修正**：
  - 對於任意三維複數值向量場 $\vec{V} = \left|V_1\right|e^{i\delta_1}\vec{e}_1 + \left|V_2\right|e^{i\delta_2}\vec{e}_2 + \left|V_3\right|e^{i\delta_3}\vec{e}_3$，三個分量的相位角 $\delta_1, \delta_2, \delta_3$ **沒有任何理由必須相等**！
  - 即使橫波條件將單頻平面行波的 $\vec{E}_0, \vec{B}_0$ 縮減為橫向平面內的**兩個分量**，這兩個分量之間仍可有非零的**相對相位角**——因此，即使抽出一個共同絕對相位角，剩餘振幅向量通常**仍是複數向量**（並非總能化為實向量）！
  - 同時，由 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 可見：在 $\vec{k}$ 為實向量時，$\vec{B}_0$ 兩分量間的相對相位角與 $\vec{E}_0$ 兩分量間的相對相位角精確相同（未來導體中 $\vec{k}$ 取複數時則另有關聯）。
- **引出下一子題（[第 108 集](108-polarization-of-em-waves.md)）——電磁波的偏振（Polarization）** [▶ 42:24](https://youtu.be/QY4mVTmTXGA?t=2544)：
  - **定義**：單頻均勻平面電磁行波的偏振就是「**電場的方向**」（落於與波向量垂直的橫向平面內）；
  - 依兩橫向分量間的振幅比與相對相位角，將區分為**直線偏振（簡稱線偏振）**、**圓偏振（左旋／右旋）**、**橢圓偏振（左旋／右旋）**等類型。

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」3-1 錄影逐字稿（whisper large-v3-turbo，44:15）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.2.2–§9.2.3 整理。*

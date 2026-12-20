---
course: 電磁學（一）（中興大學物理系）
episode: 43
lecture: 電磁學（一）15-1 求解 Laplace 方程之例題六
date: 2020-12-21（YouTube 上傳日）
video: https://youtu.be/ejyDisnvV-w
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Example 3.8（pp. 146–148，Eqs. 3.74–3.77，Fig. 3.24）（PDF pp. 165–167）
---

# 第 43 集 · 電磁學（一）15-1：求解 Laplace 方程之例題六——均勻外電場中的電中性金屬球（Griffiths Ex. 3.8） [▶ 影片](https://youtu.be/ejyDisnvV-w)

← 上一集：[042（求解 Laplace 方程之例題四五）](042-laplace-equation-examples-4-5.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[044（求解 Laplace 方程之例題七）](044-laplace-equation-example-7.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 43 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（55:03，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Example 3.8（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 開頭 `00:00` 出現雜音（實為「今天是冬至」）；其餘常見聽錯包括「$E_0\vec{e}_z$」→ E10乘上EZ／10EZ／一零乘上一零、「微觀系統」→ 圍觀系統、「埃（angstrom）」→ Om、「附加常數」→ 複雜常數、「$\vec{e}_r$」→ 1 2、「$\vec{e}_z$」→ 一粒、「負梯度」→ 附體度／復梯度／負輕度、「常數」→ 長度、「$3\epsilon_0 E_0\cos\theta$」→ 三倍的E0乘上cosθ再多成一個Y0、「$\epsilon_0$」→ Y0、「軸對稱」→ 軸對稱、「勒讓得多項式」→ 惡讓得多上式、「徑向」→ 鏡像。板書安靜空檔（`30:30–31:56`、`38:34–40:28`、`48:08–49:38`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集完整精講課本第三章最富物理洞見的球座標經典題——**例題六（Griffiths Example 3.8）**：將半徑 $R$ 的電中性金屬球置於充滿全空間的均勻靜電場 $\vec{E}_0 = E_0\vec{e}_z$ 中，求靜電平衡後的球外靜電勢、靜電場與表面感應電荷分布。全集聚焦四大關鍵觀念：（1）為何這個看似「不切實際」的無限均勻場問題，對微觀／小宏觀系統而言是絕佳實用近似；（2）處理無窮遠非零邊界條件 $V \to -E_0 r\cos\theta + C$ 時，學會**保留並控制發散形式**（保留 $A_1 r P_1$ 而非見發散就全殺）；（3）從自由度與物理場 $\vec{E}$ 不可依賴任意常數兩重理由，論證 $V_0 = C$（消去 $1/r$ 單極項）；（4）算出感應面電荷密度 $\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$，並由球內總場為零免費收穫「$\cos\theta$ 帶電球殼內部產生嚴格均勻電場 $-E_0\vec{e}_z$」的重要結論！

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 問題設定、物理圖像與「不切實際」模型的實用價值](#1-問題設定物理圖像與不切實際模型的實用價值)
- [2. 套用兩道邊界條件：保留與控制發散、勒讓德基底線性獨立](#2-套用兩道邊界條件保留與控制發散勒讓德基底線性獨立)
  - [2.1 無窮遠邊界條件（$r \to +\infty$）求 $A_\ell$](#21-無窮遠邊界條件r-to-infty求-a_ell)
  - [2.2 金屬球面等勢邊界條件（$r = R$）求 $B_\ell$ 與論證 $V_0 = C$](#22-金屬球面等勢邊界條件r--r求-b_ell-與論證-v_0--c)
- [3. 球外靜電場 $\vec{E}\left(r,\theta\right)$ 與表面感應面電荷密度 $\sigma\left(\theta\right)$](#3-球外靜電場-vecelefrthetaright-與表面感應面電荷密度-sigmaleftthetaright)
- [4. 免費收穫：$\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$ 球殼在球內產生均勻電場](#4-免費收穫sigmaleftthetaright--3epsilon_0-e_0costheta-球殼在球內產生均勻電場)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 問題設定、電力線物理圖像、無窮遠漸近與「不切實際模型」的實用近似意義 | [▶ 00:00](https://youtu.be/ejyDisnvV-w?t=0) | §3.3.2 Ex. 3.8, Fig. 3.24（pp. 146–147） |
| 邊界條件一（$r\to\infty$）：保留與控制發散形式，由基底線性獨立定出 $A_\ell$ | [▶ 15:06](https://youtu.be/ejyDisnvV-w?t=906) | §3.3.2 Eq. 3.74（p. 147） |
| 邊界條件二（$r=R$）：定出 $B_\ell$，以兩理由論證 $V_0 = C$ 得完整 $V\left(r,\theta\right)$ | [▶ 24:22](https://youtu.be/ejyDisnvV-w?t=1462) | §3.3.2 Eqs. 3.75–3.76（p. 147） |
| 拆項取負梯度求球外靜電場 $\vec{E}$、驗證切向場抵消並求 $\sigma\left(\theta\right)$ | [▶ 40:28](https://youtu.be/ejyDisnvV-w?t=2428) | §3.3.2 Eq. 3.77（pp. 147–148） |
| 結尾洞見：由球內總場歸零反推 $\cos\theta$ 面電荷球殼的球內均勻場 | [▶ 49:38](https://youtu.be/ejyDisnvV-w?t=2978) | §3.3.2 Ex. 3.9 伏筆（p. 149） |

---

## 1. 問題設定、物理圖像與「不切實際」模型的實用價值

[▶ 00:00](https://youtu.be/ejyDisnvV-w?t=0)

- **題目設定**：
  將一半徑為 $R$、原先電中性的正圓金屬球放入充滿整個三維空間的均勻靜電場 $\vec{E}_0 = E_0\vec{e}_z$ 中。靜電感應並達到靜電平衡後，金屬球內部處處 $\vec{E} = \vec{0}$、$\rho = 0$ 且整個金屬球為等靜電勢體。求球外區域 $\Omega = \left\{r > R\right\}$ 中的靜電勢 $V$、靜電場 $\vec{E}$ 與表面感應面電荷密度 $\sigma$。
- **座標與對稱性**：
  取座標原點於球心、$+z$ 軸沿原先均勻靜電場方向。系統明顯具繞 $z$ 軸的**軸對稱性**（與方位角 $\phi$ 無關），在無電荷區域 $\Omega = \left\{r > R\right\}$ 中滿足 Laplace 方程，其軸對稱一般解為：
  $$
  V\left(r, \theta\right) = \sum_{\ell=0}^{\infty} \left(A_\ell r^\ell + \frac{B_\ell}{r^{\ell+1}}\right) P_\ell\left(\cos\theta\right)
  $$
  邊界 $\partial\Omega$ 包含兩部分：**金屬球面 $r = R$** 與**無窮遠球面 $r \to +\infty$**。
- **無窮遠處為何不是 $V \to 0$？**（[▶ 05:41](https://youtu.be/ejyDisnvV-w?t=341)）：
  - 感應電荷局限在球面 $r = R$ 附近，它們產生的電場在 $r \to +\infty$ 時迅速衰減至 $\vec{0}$，故遠處總電場必趨向原均勻電場：
    $$
    \vec{E}\left(\vec{r}\right) \xrightarrow{r \to +\infty} E_0\vec{e}_z \neq \vec{0}
    $$
  - 記住鐵則 $\vec{E} = -\nabla V$ 恆成立：只有在切合實際、遠處 $\vec{E} \to \vec{0}$ 的問題裡，$V$ 才趨向常數（常取為 $0$）；本題遠處 $\vec{E} \to E_0\vec{e}_z$，故 $V$ 在無窮遠不會趨於常數！
- `【口頭】` **「不切實際」的理想模型有何實用價值？**（[▶ 12:29](https://youtu.be/ejyDisnvV-w?t=749)）：
  現實中沒人能造出比宇宙還大的均勻電場。但若在實驗室中把一個微觀系統（邊長 $\sim 100\text{–}1000\text{ \AA}$）或微小宏觀系統（邊長 $\sim 10^{-2}\text{ cm}$），放進邊長 $10\text{–}100\text{ cm}$ 的均勻電場腔體內，兩者尺度比極為懸殊——對小系統而言，外場範圍近似於無限大，本題正是極佳的物理近似！

---

## 2. 套用兩道邊界條件：保留與控制發散、勒讓德基底線性獨立

### 2.1 無窮遠邊界條件（$r \to +\infty$）求 $A_\ell$

[▶ 15:06](https://youtu.be/ejyDisnvV-w?t=906)

1. **寫出無窮遠漸近電勢**：由 $-\nabla V \xrightarrow{r\to\infty} E_0\vec{e}_z$，心算得
   $$
   V\left(r, \theta\right) \xrightarrow{r \to +\infty} -E_0 z + C = -E_0 r\cos\theta + C = C\,P_0\left(\cos\theta\right) - E_0 r\,P_1\left(\cos\theta\right)
   $$
   其中 $C$ 為任意附加常數（先保留，別急著設 $0$！），且 $1 = P_0\left(\cos\theta\right)$、$\cos\theta = P_1\left(\cos\theta\right)$。
2. **關鍵撇步：保留並控制發散形式**（[▶ 18:11](https://youtu.be/ejyDisnvV-w?t=1091)）：
   - 一般解中，當 $r \to +\infty$ 時，所有 $B_\ell / r^{\ell+1}$ 項均自動衰減為 $0$，而從 $A_1 r P_1, A_2 r^2 P_2, \dots$ 開始全都會發散。
   - **切忌見發散就全設成 $0$**！本題目標漸近式 $-E_0 r P_1$ 本身就是以 $r^1$ 的形式發散——因此必須保留 $r^1$ 發散項、僅消去不合形式的高階發散項（$r^2, r^3, \dots$）！
3. **利用勒讓德基底 $\left\{P_\ell\right\}$ 的線性獨立性比對係數**（[▶ 21:16](https://youtu.be/ejyDisnvV-w?t=1276)）：
   兩側以基底 $\left\{P_0, P_1, P_2, \dots\right\}$ 逐階比對係數：
   $$
   A_0 = C, \qquad A_1 = -E_0, \qquad A_\ell = 0 \quad \left(\ell \ge 2\right)
   $$

### 2.2 金屬球面等勢邊界條件（$r = R$）求 $B_\ell$ 與論證 $V_0 = C$

[▶ 24:22](https://youtu.be/ejyDisnvV-w?t=1462)

1. **代入球面等勢條件 $V\left(R, \theta\right) = V_0 = V_0\,P_0\left(\cos\theta\right)$**：
   將已求得的 $A_\ell$ 代入一般解並取 $r = R$：
   $$
   \left(C + \frac{B_0}{R}\right) P_0\left(\cos\theta\right) + \left(-E_0 R + \frac{B_1}{R^2}\right) P_1\left(\cos\theta\right) + \sum_{\ell=2}^{\infty} \frac{B_\ell}{R^{\ell+1}} P_\ell\left(\cos\theta\right) = V_0\,P_0\left(\cos\theta\right)
   $$
2. **再度依基底線性獨立逐階求解 $B_\ell$**（[▶ 28:30](https://youtu.be/ejyDisnvV-w?t=1710)）：
   - $P_0$ 項：$C + \dfrac{B_0}{R} = V_0 \implies B_0 = \left(V_0 - C\right) R$
   - $P_1$ 項：$-E_0 R + \dfrac{B_1}{R^2} = 0 \implies B_1 = E_0 R^3$
   - $P_\ell$（$\ell \ge 2$）項：$B_\ell = 0$
3. **代回一般解得暫定式**（[▶ 31:56](https://youtu.be/ejyDisnvV-w?t=1916)）：
   $$
   V\left(r, \theta\right) = C + \frac{\left(V_0 - C\right)R}{r} - E_0 r\cos\theta + E_0\frac{R^3}{r^2}\cos\theta
   $$
4. **為何必定 $V_0 = C$？（兩重理由徹底消去 $B_0/r$ 項）**（[▶ 33:59](https://youtu.be/ejyDisnvV-w?t=2039)）：
   - **理由一（自由度觀點）**：靜電勢先天只有**一個**可任意選取的附加常數自由度，不可能同時存在兩個獨立任選的常數 $C$ 與 $V_0$。
   - **理由二（物理觀測量檢驗）**：若保留 $\dfrac{\left(V_0 - C\right)R}{r}$，取負梯度後真實物理量靜電場 $\vec{E}$ 中竟會冒出一項 $\dfrac{\left(V_0 - C\right)R}{r^2}\vec{e}_r$，依賴於毫無物理意義的任意參考常數——絕不可能！（從電中性來看，金屬球總電量 $Q = 0$，亦強制 $1/r$ 單極項 $B_0 = 0$。）
   - 故必有 $V_0 = C$；再把這唯一一個任意常數選取為 $C = 0$，即得最終球外靜電勢（Griffiths Eq. 3.76）：
     $$
     V\left(r, \theta\right) = -E_0 r\cos\theta + E_0\frac{R^3}{r^2}\cos\theta = -E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta
     $$

---

## 3. 球外靜電場 $\vec{E}\left(r,\theta\right)$ 與表面感應面電荷密度 $\sigma\left(\theta\right)$

[▶ 40:28](https://youtu.be/ejyDisnvV-w?t=2428)

- **巧妙拆項取負梯度**（利用梯度線性性）：
  - 第一項寫回直角座標 $-E_0 z$，直接心算得 $-\nabla\left(-E_0 z\right) = E_0\vec{e}_z$。
  - 第二項以球座標梯度公式 $\nabla f = \dfrac{\partial f}{\partial r}\vec{e}_r + \dfrac{1}{r}\dfrac{\partial f}{\partial\theta}\vec{e}_\theta$ 計算：
    $$
    -\nabla\left(E_0\frac{R^3}{r^2}\cos\theta\right) = E_0\frac{R^3}{r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)
    $$
  - 合併得球外總靜電場：
    $$
    \vec{E}\left(r, \theta\right) = E_0\vec{e}_z + E_0\frac{R^3}{r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)
    $$
    （第二項正好是位於球心、電偶極矩 $\vec{p} = 4\pi\epsilon_0 R^3 E_0\vec{e}_z$ 的**理想電偶極場**！）

- **計算金屬球表面感應面電荷密度 $\sigma\left(\theta\right)$**（[▶ 42:36](https://youtu.be/ejyDisnvV-w?t=2556)）：
  - 由導體表面界面連接條件（內部 $\vec{E} = \vec{0}$），外側緊鄰球面處滿足 $\vec{E}\left(R, \theta\right) = \dfrac{\sigma\left(\theta\right)}{\epsilon_0}\vec{e}_r$。
  - 將 $r = R$ 代入 $\vec{E}\left(r, \theta\right)$，並把 $\vec{e}_z$ 換回球座標單位向量 $\vec{e}_z = \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta$：
    $$
    \vec{E}\left(R, \theta\right) = E_0\left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right) + E_0\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right) = 3E_0\cos\theta\,\vec{e}_r
    $$
  - **絕佳驗算**：$\vec{e}_\theta$（切向分量）精確抵消為 $0$，完美符合導體靜電平衡時表面電場必垂直切面的性質！
  - 於是面電荷密度為（Griffiths Eq. 3.77）：
    $$
    \sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta
    $$

---

## 4. 免費收穫：$\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$ 球殼在球內產生均勻電場

[▶ 49:38](https://youtu.be/ejyDisnvV-w?t=2978)

觀察球外解的清晰結構：
- 第一項（$-E_0 r\cos\theta \leftrightarrow E_0\vec{e}_z$）來自**原先外加均勻電場**；
- 第二項（$E_0\dfrac{R^3}{r^2}\cos\theta \leftrightarrow E_0\dfrac{R^3}{r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)$）完全來自**球面感應面電荷 $\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$**。

現在反觀**金屬球內部（$r < R$）**：
- 球內任一點的總靜電場同樣等於「原外場 $E_0\vec{e}_z$」加上「球面感應電荷 $\sigma\left(\theta\right)$ 在球內產生的電場 $\vec{E}_\sigma$」。
- 因為金屬球已達靜電平衡，球內處處 $\vec{E}_{\text{total}} = \vec{0}$，立即反推出：
  $$
  \vec{E}_\sigma\left(\vec{r}\right) = -E_0\vec{e}_z \qquad \left(\text{對所有 } r < R\right)
  $$
- **重要結論**：一個半徑 $R$、內部無電荷的空心球殼，若在其球面貼上分布為 $\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$ 的面電荷，則它在**球殼內部**將產生處處大小相等、方向一致的**嚴格均勻電場 $-E_0\vec{e}_z$**（而在球殼外部產生純理想電偶極場）！

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 遠場邊界條件（$r\to\infty$） | $V \to -E_0 r\cos\theta + C = C P_0 - E_0 r P_1$ | **保留並控制發散形式** $\implies A_0=C,\ A_1=-E_0,\ A_{\ge 2}=0$ |
| 球面條件與常數檢驗 | $B_0 = \left(V_0 - C\right)R$，$B_1 = E_0 R^3$，$B_{\ge 2} = 0$ | 物理場不可依賴任意常數 $\implies V_0 = C$（$B_0 = 0$） |
| 球外靜電勢（Ex. 3.8） | $V\left(r, \theta\right) = -E_0\left(r - \dfrac{R^3}{r^2}\right)\cos\theta$ | 取 $C = V_0 = 0$ |
| 球外靜電場 | $\vec{E}\left(r, \theta\right) = E_0\vec{e}_z + E_0\dfrac{R^3}{r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)$ | 外場＋等效電偶極場（$\vec{p} = 4\pi\epsilon_0 R^3 E_0\vec{e}_z$） |
| 表面感應面電荷密度 | $\sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$ | $r=R$ 時 $\vec{e}_\theta$ 完美抵消，$\vec{E} = 3E_0\cos\theta\,\vec{e}_r$ |
| 免費附贈結論 | 球面帶電 $\sigma = 3\epsilon_0 E_0\cos\theta$ 時，球內電場恆為均勻場 $-E_0\vec{e}_z$ | 由球內 $\vec{E}_0 + \vec{E}_\sigma = \vec{0}$ 直接推得 |

---

## 6. 與後續集數的連結

- **例題七（第 44 集，Griffiths Example 3.9）**：下節將直接把本集結尾「球面給定面電荷密度 $\sigma_0\left(\theta\right)$（特例 $\sigma_0 = k\cos\theta$）」作為一般邊值問題求解，同步處理球內外兩區並套用 $V$ 連續與法向導數跳躍連接條件，正面驗證本集免費推得的球內均勻場與球外偶極場！
- **函數與向量（第 45 集）**：本集兩度仰賴「勒讓德多項式作為基底具線性獨立性」來直接比對係數；第 45 集將把函數正交性與向量空間內積徹底打通。

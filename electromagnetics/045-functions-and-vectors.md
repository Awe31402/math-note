---
course: 電磁學（一）（中興大學物理系）
episode: 45
lecture: 電磁學（一）15-3 函數與向量
date: 2020-12-21（YouTube 上傳日）
video: https://youtu.be/cyM--azjUYM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Example 3.9（pp. 148–149，Eqs. 3.85–3.87）（PDF pp. 167–168）＋ 函數空間與向量空間對應（講者自編，銜接量子力學）
---

# 第 45 集 · 電磁學（一）15-3：例題七收尾（$\sigma=k\cos\theta$ 與例題六閉環驗證）與「函數就是向量」的線性代數打通 [▶ 影片](https://youtu.be/cyM--azjUYM)

← 上一集：[044（求解 Laplace 方程之例題七）](044-laplace-equation-example-7.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[046（靜電勢的多極展開及電偶極）](046-multipole-expansion-dipole.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 45 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（45:10，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Example 3.9（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 逐字稿未唸出之板書細節，列在文末清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「徑向」→ 鏡像、「$P_1$」→ PE、「$\epsilon_0$」→ Y0、「$E_0\vec{e}_z$」→ 10EC、「基底」→ 基地／記憶底、「正交／正交性」→ 正招／正照／證照、「歸一化／歸一正交基底」→ 皈依化／歸1正照基底、「角標（下標）」→ 交標／較標／小標／找標、「行矩陣（列向量）」→ 杭矩陣／航矩陣／橫矩正、「定義域」→ 定義率／定義欲、「若且唯若」→ 弱且為弱／弱且微弱、「$D$ 維」→ 大低維／低位、「向量」→ 相量／效量／上量、「物理數學四」→ 物理數學師、「$\vec{e}_1, \vec{e}_2, \vec{e}_3$」→ 11、12、13、「$A_k\left(i\right)$」→ A1括號i。板書空檔（`14:15–15:18`）字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集先為第三章的七道分離變數例題畫上完美句點：總結例題七（Griffiths Example 3.9）的求解步驟並留下「為何未顯式用到 $E_\parallel$ 連續條件卻自動成立」的習題，再以特例 $\sigma\left(\theta\right) = k\cos\theta = k P_1\left(\cos\theta\right)$ 算出球內均勻電場 $-\frac{k}{3\epsilon_0}\vec{e}_z$，並與第 43 集例題六的導體球感應電荷形成嚴絲合縫的閉環驗證；下半場講者特別開闢專題《**函數與向量**》（為大三**量子力學**打地基），用「**解放思想——把自變數 $x$ 寫進下標變成無窮維行矩陣、反過來把向量下標 $i$ 寫進括號變成離散函數**」的雙向打通，徹底釐清為何函數也能定義**線性獨立、基底、內積（積分）、正交性與長度**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題七收尾、$E_\parallel$ 連續性思考題與 $\sigma = k\cos\theta$ 特例](#1-例題七收尾e_parallel-連續性思考題與-sigma--kcostheta-特例)
  - [1.1 三條連接條件為何只用了兩條？](#11-三條連接條件為何只用了兩條)
  - [1.2 特例 $\sigma\left(\theta\right) = k\cos\theta$ 與例題六的閉環對照](#12-特例-sigmaleftthetaright--kcostheta-與例題六的閉環對照)
- [2. 專題：函數與向量（銜接大三量子力學）](#2-專題函數與向量銜接大三量子力學)
  - [2.1 複習向量空間術語與困惑的來源](#21-複習向量空間術語與困惑的來源)
  - [2.2 解放思想：函數就是無窮維向量，向量就是離散函數](#22-解放思想函數就是無窮維向量向量就是離散函數)
  - [2.3 類比推廣：函數的線性獨立、內積、正交性與長度](#23-類比推廣函數的線性獨立內積正交性與長度)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 待確認清單](#4-待確認清單)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題七總結、只用兩條連接條件的習題檢驗（$E_\parallel$ 連續性） | [▶ 00:00](https://youtu.be/cyM--azjUYM?t=0) | §3.3.2 Ex. 3.9（pp. 148–149） |
| 例題七特例 $\sigma\left(\theta\right) = k\cos\theta$ 推球內均勻場，與例題六閉環比對 | [▶ 05:42](https://youtu.be/cyM--azjUYM?t=342) | §3.3.2 Eqs. 3.85–3.87（p. 149） |
| 複習向量空間概念（線性獨立、基底、內積、歸一正交基底） | [▶ 15:18](https://youtu.be/cyM--azjUYM?t=918) | —（銜接第 1 集與量子力學） |
| 解放思想：函數 $\leftrightarrow$ 無窮維行矩陣（$x$ 當下標）；向量 $\leftrightarrow$ 離散函數（$i$ 當自變數） | [▶ 24:41](https://youtu.be/cyM--azjUYM?t=1481) | —（講者自編，詳見物數四） |
| 函數的線性獨立、內積（積分）與勒讓得多項式正交性幾何意義 | [▶ 35:29](https://youtu.be/cyM--azjUYM?t=2129) | —（函數空間基礎） |

---

## 1. 例題七收尾、$E_\parallel$ 連續性思考題與 $\sigma = k\cos\theta$ 特例

[▶ 00:00](https://youtu.be/cyM--azjUYM?t=0)

### 1.1 三條連接條件為何只用了兩條？

- 回顧第 44 集例題七（半徑 $R$ 絕緣球殼表面給定面電荷密度 $\sigma\left(\theta\right)$）：
  1. 用**第一連接條件**（$V$ 在 $r = R$ 連續）得 $B_\ell = A_\ell R^{2\ell+1}$。
  2. 用**第二連接條件**（$E_r$ 跳躍 $\sigma/\epsilon_0$）配合 $P_\ell$ 正交性與 $\int_{-1}^{1} P_\ell^2 dx = \frac{2}{2\ell+1}$，已唯一算出所有 $A_\ell$（從而定出所有 $B_\ell$ 與球內外 $V, \vec{E}$）。
- **課堂思考題與習題**（[▶ 03:38](https://youtu.be/cyM--azjUYM?t=218)）：
  > 界面連接條件其實有**三條**（$V$ 連續、$E_\perp$ 跳躍 $\sigma/\epsilon_0$、**$E_\parallel$ 連續**）。我們只用到前兩條就求出定解了，萬一取負梯度後的球內外靜電場不滿足「平行分量 $E_\parallel$ 連續」怎麼辦？請回去把定解取負梯度，親自檢驗平行於球面的分量是否連續！
  - 以下**不是逐字稿內容**，是依球座標梯度與電勢連續性推論的：
    在球面 $r = R$ 上，因軸對稱，$E_\phi = 0$，唯一的切向（平行）分量是 $E_\theta = -\dfrac{1}{r}\dfrac{\partial V}{\partial\theta}$。由於第一條件已保證對所有 $\theta \in \left[0, \pi\right]$ 恆有 $V_{\text{in}}\left(R, \theta\right) \equiv V_{\text{out}}\left(R, \theta\right)$，將該恆等式兩側直接對 $\theta$ 偏微分再同除以 $-R$，立刻得出
    $$
    E_{\theta,\text{in}}\left(R, \theta\right) = -\frac{1}{R}\left.\frac{\partial V_{\text{in}}}{\partial\theta}\right|_{r=R} = -\frac{1}{R}\left.\frac{\partial V_{\text{out}}}{\partial\theta}\right|_{r=R} = E_{\theta,\text{out}}\left(R, \theta\right)
    $$
    因此 $E_\parallel$ 連續已自動蘊含在「整個界面的 $V$ 連續」之中！

### 1.2 特例 $\sigma\left(\theta\right) = k\cos\theta$ 與例題六的閉環對照

[▶ 05:42](https://youtu.be/cyM--azjUYM?t=342)

- **給定特例面電荷密度**：$\sigma\left(\theta\right) = k\cos\theta$（$k > 0$）。
- **敏銳識別基底**：$\cos\theta = P_1\left(\cos\theta\right)$！
- 代入例題七的第二連接條件：
  $$
  \epsilon_0 \sum_{\ell=0}^{\infty} \left(2\ell + 1\right) A_\ell R^{\ell-1} P_\ell\left(\cos\theta\right) = k\,P_1\left(\cos\theta\right)
  $$
- 由勒讓德多項式基底 $\left\{P_\ell\right\}$ 的**線性獨立性**逐階比對係數（註：講者當時板書一度將 $R^{\ell-1}$ 誤寫成 $R^{\ell+1}$，已於[第 46 集](046-multipole-expansion-dipole.md)開頭更正，本筆記直接列出正確式）：
  $$
  A_\ell = 0 \quad \left(\ell \neq 1\right), \qquad 3\epsilon_0 A_1 = k \implies A_1 = \frac{k}{3\epsilon_0}
  $$
- **球內靜電勢與靜電場（$r \le R$）**（[▶ 07:45](https://youtu.be/cyM--azjUYM?t=465)）：
  $$
  V_{\text{in}}\left(r, \theta\right) = A_1 r P_1\left(\cos\theta\right) = \frac{k}{3\epsilon_0} r\cos\theta = \frac{k}{3\epsilon_0} z \implies \vec{E}_{\text{in}} = -\nabla V_{\text{in}} = -\frac{k}{3\epsilon_0}\vec{e}_z
  $$
  絕緣球殼表面黏貼 $\sigma\left(\theta\right) = k\cos\theta$ 時，球殼**內部產生嚴格均勻的靜電場**！
- **與例題六（第 43 集）的完美閉環**（[▶ 09:51](https://youtu.be/cyM--azjUYM?t=591)）：
  - 在例題六中，電中性金屬球置於外加均勻場 $\vec{E}_0 = E_0\vec{e}_z$，達靜電平衡後球內總場為 $\vec{0}$，意味著表面感應電荷在球內產生的場必為 $-E_0\vec{e}_z$。
  - 與此處結果 $-\dfrac{k}{3\epsilon_0}\vec{e}_z$ 直接比對（暗中引用了唯一性定理），立即得 $k = 3\epsilon_0 E_0 \implies \sigma\left(\theta\right) = 3\epsilon_0 E_0\cos\theta$，與第 43 集結果絲毫不差！
- **習題進度**（[▶ 12:29](https://youtu.be/cyM--azjUYM?t=749)）：講者提及例題六後已講過課本 Problem 3.21，另於黑板列出例題七後可做的三道第三章習題（見文末 `⚠️ 待確認`）。

---

## 2. 專題：函數與向量（銜接大三量子力學）

[▶ 14:48](https://youtu.be/cyM--azjUYM?t=888)

講者強調本專題對大三學習**量子力學（quantum mechanics）**極為關鍵（完整嚴格理論見講者的《物理數學四》課程）。

### 2.1 複習向量空間術語與困惑的來源

[▶ 15:18](https://youtu.be/cyM--azjUYM?t=918)

- 回顧第一週（第 1–2 集）與高中學過的所有「向量專屬概念」：
  - **線性獨立（linear independence）** $\to$ 定義空間**維數（dimension）** $\to$ 定義**基底（basis）**（向量線性獨立且個數等於維數 $\implies$ 任一向量可唯一表為基底的線性組合）。
  - **內積（inner product）**：幾何上與投影相連；在直角座標系中表為對應分量乘積之和
    $$
    \vec{A}\cdot\vec{B} = \sum_{i=1}^{3} A_i B_i
    $$
  - **長度（範數）**：$\left|\vec{A}\right| = \sqrt{\vec{A}\cdot\vec{A}}$（非零向量自身內積必 $> 0$）。
  - **歸一化（normalization）**與單位向量 $\vec{e}_A = \vec{A}/\left|\vec{A}\right|$（`【口頭】` 講者笑稱切勿把「歸一化」誤寫成「皈依化」）。
  - **正交（orthogonality）**：$\vec{A}\cdot\vec{B} = 0$；長度均為 $1$ 且兩兩正交者稱**歸一正交基底（orthonormal basis）**。
- **核心困惑**（[▶ 22:36](https://youtu.be/cyM--azjUYM?t=1356)）：
  這些明明全是「向量」的術語，為什麼在第三章卻不斷說勒讓得多項式（函數！）是一組**基底**、**線性獨立**、**完備**，甚至稱 $\int_{-1}^{1} P_\ell\left(x\right) P_{\ell'}\left(x\right) dx = 0$ 為「**內積**等於零、兩兩**正交**」？

### 2.2 解放思想：函數就是無窮維向量，向量就是離散函數

[▶ 24:41](https://youtu.be/cyM--azjUYM?t=1481)

答案只需一步**「解放思想」**——函數與向量本是同一件事的兩種寫法！

1. **為何「函數就是向量」？（把自變數 $x$ 寫進下標）**
   - 三維向量 $\vec{A} = A_1\vec{e}_1 + A_2\vec{e}_2 + A_3\vec{e}_3$ 在直角座標下可記成三列的行矩陣（列向量）$\begin{bmatrix} A_1 \\ A_2 \\ A_3 \end{bmatrix}$，簡寫為 $\left[A_i\right]_{i=1,2,3}$。
   - 面對單元函數 $f\left(x\right)$（例如定義域 $x \in \left[1, 4\right]$ 或 $x \in \left[-1, 1\right]$）：**拿掉括號，把自變數 $x$ 寫到右下角當作分量下標 $f_x$**！
   - 依慣例把較小的 $x$ 排在上方、較大的 $x$ 排在下方，排成行矩陣：
     - 例如在 $x \in \left[-1, 1\right]$ 上，最上面是「第 $-1$ 個分量」$f_{-1}$，中間有「第 $0$ 個分量」$f_0$、「第 $0.5$ 個分量」$f_{0.5}$、「第 $1/\sqrt{2}$ 個分量」$f_{1/\sqrt{2}}$，最下面是「第 $1$ 個分量」$f_1$……共有**無窮多個連續分量**！
   - 因此，**函數 $f\left(x\right)$ 就是無窮維向量空間中的一個向量**，其自變數 $x$ 正扮演有限維向量分量指標 $i$ 的角色！

2. **反過來，為何「向量就是函數」？（把下標 $i$ 寫進括號）**（[▶ 32:21](https://youtu.be/cyM--azjUYM?t=1941)）
   - 什麼是函數？就是**數目字到數目字的對應**（例如 $f\left(x\right) = x^2$ 把 $0\mapsto 0, 1\mapsto 1, 2\mapsto 4, -3\mapsto 9, 6\mapsto 36$）。
   - 取三維向量 $\vec{A} = -3\vec{e}_1 + 2\vec{e}_2 + 16\vec{e}_3$（$A_1 = -3,\ A_2 = 2,\ A_3 = 16$），把下標 $i$ 提進括號改寫成 $A\left(i\right)$：
     $$
     A\left(1\right) = -3, \qquad A\left(2\right) = 2, \qquad A\left(3\right) = 16
     $$
     這正是從 $\left\{1, 2, 3\right\}$ 到實數的「數目字到數目字的對應」——所以**向量本身就是定義在離散指標集上的函數**！

### 2.3 類比推廣：函數的線性獨立、內積、正交性與長度

[▶ 35:29](https://youtu.be/cyM--azjUYM?t=2129)

兩邊思想打通後，所有向量定義只需將「離散下標 $i \in \left\{1, \dots, D\right\}$ 與求和 $\sum_i$」替換為「連續自變數 $x \in \left[a, b\right]$ 與積分 $\int_a^b dx$」，即可無縫移植到函數空間：

| 概念 | $D$ 維向量空間（離散指標 $i = 1, \dots, D$） | 實函數空間（連續自變數 $x \in \left[a, b\right]$） |
|---|---|---|
| **向量／函數本體** | $\vec{A} \leftrightarrow \left[A\left(i\right)\right]_{i=1}^D$ | $f \leftrightarrow \left[f_x\right]_{x \in \left[a, b\right]}$（無窮維向量） |
| **線性獨立** | $\sum_{k=1}^{D} c_k A_k\left(i\right) = 0\ \left(\forall i\right)$ 唯一解為 $c_1 = \cdots = c_D = 0$ | $\sum_{k=1}^{D} c_k f_k\left(x\right) = 0\ \left(\forall x \in \left[a, b\right]\right)$ 唯一解為 $c_1 = \cdots = c_D = 0$ |
| **內積** | $\vec{A}\cdot\vec{B} = \sum_{i=1}^{D} A_i B_i$ | $\left\langle f, g \right\rangle = \int_a^b f\left(x\right) g\left(x\right) dx$ |
| **正交條件** | $\sum_{i=1}^{D} A_i B_i = 0$ | $\int_a^b f\left(x\right) g\left(x\right) dx = 0$（如 $\int_{-1}^{1} P_\ell\left(x\right) P_{\ell'}\left(x\right) dx = 0$） |
| **長度（範數）** | $\left|\vec{A}\right| = \sqrt{\sum_{i=1}^{D} A_i^2}$ | 講者留給同學自行思考（見下推論） |

- 關於「函數的長度」思考題（[▶ 44:00](https://youtu.be/cyM--azjUYM?t=2640)），以下**不是逐字稿內容**，是依上述函數內積對應推論的：
  比照向量長度 $\left|\vec{A}\right| = \sqrt{\vec{A}\cdot\vec{A}}$，實函數 $f\left(x\right)$ 在區間 $\left[a, b\right]$ 上的長度（$L^2$ 範數）即定義為 $\left\|f\right\| = \sqrt{\left\langle f, f \right\rangle} = \sqrt{\int_a^b \left[f\left(x\right)\right]^2 dx}$；例如第 41 集勒讓得多項式滿足 $\left\|P_\ell\right\| = \sqrt{\frac{2}{2\ell + 1}}$，故除以 $\sqrt{\frac{2}{2\ell+1}}$ 即可將 $\left\{P_\ell\right\}$ 歸一化為歸一正交基底。

---

## 3. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 例題七特例（$\sigma = k\cos\theta$） | $V_{\text{in}} = \dfrac{k}{3\epsilon_0}r\cos\theta = \dfrac{k}{3\epsilon_0}z$，$\vec{E}_{\text{in}} = -\dfrac{k}{3\epsilon_0}\vec{e}_z$ | $k = 3\epsilon_0 E_0$ 完美銜接例題六（Ex. 3.8） |
| 函數 $\leftrightarrow$ 向量對應 | $f\left(x\right) \leftrightarrow f_x$（無窮維行矩陣）；$A_i \leftrightarrow A\left(i\right)$（離散函數） | 連續指標 $x$ 對應離散指標 $i$ |
| 函數線性獨立 | $\sum_{k=1}^{D} c_k f_k\left(x\right) = 0\ \forall x \iff c_1 = \cdots = c_D = 0$ | 本課程首次給出函數線性獨立定義 |
| 實函數內積與正交 | $\left\langle f, g\right\rangle = \int_a^b f\left(x\right) g\left(x\right) dx$；正交 $\iff \left\langle f, g\right\rangle = 0$ | 積分即連續指標的求和 |

---

## 4. 待確認清單

- `⚠️ 待確認`（[▶ 12:29](https://youtu.be/cyM--azjUYM?t=749)）：講者於黑板列出例題七後可做的三道課本第三章習題（不含先前已講過的 Problem 3.21），逐字稿僅說「這三個習題」，未唸出具體題號（需對照影片畫面確認）。

---

## 5. 與後續集數的連結

- **靜電勢的多極展開（第 46–48 集）**：第三章分離變數法與函數空間概念至此告一段落；下週起進入 §3.4 **多極展開（multipole expansion）**，勒讓得多項式 $P_\ell\left(\cos\theta\right)$ 將再度成為展開任意局域電荷分布遠場靜電勢（單極、偶極、四極……）的核心工具。
- **虛像法（第 49 集）**：電磁學（一）壓軸將回到 §3.2 **虛像法（method of images）**，善用唯一性定理巧解導體邊界問題。

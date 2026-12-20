---
course: 電磁學（一）（中興大學物理系）
episode: 7
lecture: 電磁學（一）3-1 數學工具（梯度、散度）
date: 2020-09-22（YouTube 上傳日）
video: https://youtu.be/daiMKHrzcow
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.2–1.2.4（pp. 13–18）與 Appendix A §A.3–A.4（pp. 576–579）（PDF pp. 32–37, 595–598）
---

# 第 7 集 · 電磁學（一）3-1：度規量綱、純量場梯度與向量場散度 [▶ 影片](https://youtu.be/daiMKHrzcow)

← 上一集：[006（三維空間正交座標系續）](006-spherical-algebraic-method-cylindrical-and-jacobian.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[008（旋度）](008-divergence-intuition-and-curl.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 7 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（54:09，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.2–1.2.4（pp. 13–18）與 Appendix A §A.3–A.4（pp. 576–579）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「梯度」常聽成「軸度／T 度／七柱／T 路」，「旋度」聽成「懸度」，「度規」聽成「杜龜／度歸／度位／柱軌」，「量綱（dimension）」聽成「量鋼／量剛」，「球座標系／圓柱座標系」聽成「求做不要細／三倍空間球坐標系／原著作比較細」，「幾何觀點」聽成「存幾何／幾個方法」，「純量場」聽成「衡量場／存量長」，「時變場／靜場」聽成「十變／實變／進場」，「偏微分」聽成「偏尾分／片維分／偏圍」，「算符」聽成「算復」，「正交」聽成「政交／證交／症狀」，「歸一正交」聽成「歸因證交」，「無窮小」聽成「無線短／臨正」，「長方體／矩形體」聽成「舉行體」，「外法線」聽成「Y 法線」，「$dV$」聽成「devolume／Evolume／底包里」，「$\partial\left(dV\right)$」聽成「partial devolume」，「$\phi$」聽成「C／F」，「$r$」聽成「2／小二」。板書安靜空檔（`18:30–21:00`、`24:49–26:49`、`32:35–34:05`、`47:12–48:42`、`53:31`）出現的字幕組與廣告詞（「请不吝点赞…」「蒸成麵棒」「day サクサク」等）為 whisper 靜音幻覺，正文一律略過。

> 這一集正式進入向量微積分的核心算符——**梯度（gradient）**與**散度（divergence）**。開場先更正上週 2-2 板書漏寫 $dq_1$ 的小筆誤、補上**度規 $h_i$ 的量綱分析**與兩道球座標習題（單位向量偏微分與座標奇異點）；接著在**凍結時間 $t$**的前提下，從座標無關的幾何定義 $dT \equiv \nabla T \cdot d\vec{r}$ 推導出一般正交座標系的**梯度通式**與「梯子斜度」直覺；後半段再從無窮小封閉曲面通量密度定義 $\nabla\cdot\vec{V} \equiv \left(\oint_{\partial\left(dV\right)} \vec{V}\cdot d\vec{A}\right) / dV$ 出發，示範六面通量兩兩成對抵消的嚴謹計算，導出一般正交座標系**散度通式**並逐步化簡出球座標系散度的標準形式。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場更正、度規量綱分析與兩道球座標習題](#1-開場更正度規量綱分析與兩道球座標習題)
  - [1.1 更正 2-2 板書筆誤與度規量綱（Dimension）](#11-更正-2-2-板書筆誤與度規量綱dimension)
  - [1.2 兩道課堂習題：單位向量偏微分與座標奇異點](#12-兩道課堂習題單位向量偏微分與座標奇異點)
- [2. 純量場的梯度（Gradient）$\nabla T$](#2-純量場的梯度gradientnabla-t)
  - [2.1 座標無關定義與「凍結時間 $t$」原則](#21-座標無關定義與凍結時間-t原則)
  - [2.2 一般正交座標系中的梯度推導與算符寫法](#22-一般正交座標系中的梯度推導與算符寫法)
  - [2.3 特例（直角、球座標）與幾何直覺（「梯子的斜度」）](#23-特例直角球座標與幾何直覺梯子的斜度)
- [3. 向量場的散度（Divergence）$\nabla \cdot \vec{V}$](#3-向量場的散度divergencenabla-cdot-vecv)
  - [3.1 $\nabla$ 算符的雙重身分與座標無關定義](#31-nabla-算符的雙重身分與座標無關定義)
  - [3.2 一般正交座標系中的六面通量推導（示範上、下兩面）](#32-一般正交座標系中的六面通量推導示範上下兩面)
  - [3.3 一般正交座標系散度通式與球座標系化簡](#33-一般正交座標系散度通式與球座標系化簡)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正 2-2 板書漏寫 $dq_1$ 與度規量綱分析 | [▶ 00:00](https://youtu.be/daiMKHrzcow?t=0) | Appendix A §A.2（p. 575） |
| 球座標習題：單位向量偏微分與座標奇異點 | [▶ 03:08](https://youtu.be/daiMKHrzcow?t=188) | §1.4.1（p. 39） |
| 純量場梯度的定義、凍結時間 $t$ 與一般正交座標推導 | [▶ 04:44](https://youtu.be/daiMKHrzcow?t=284) | §1.2.2（pp. 13–14）、App. A §A.3（p. 576） |
| 梯度的特例（直角／球座標）與幾何直覺 | [▶ 15:49](https://youtu.be/daiMKHrzcow?t=949) | §1.2.2（p. 14）、App. A Table A.1（p. 576） |
| 向量場散度的定義與無窮小長方體邊界面記號 $\partial\left(dV\right)$ | [▶ 26:49](https://youtu.be/daiMKHrzcow?t=1609) | §1.2.4（pp. 17–18）、App. A §A.4（pp. 577–578） |
| 一般正交座標系散度通式推導（上下兩面示範） | [▶ 34:36](https://youtu.be/daiMKHrzcow?t=2076) | Appendix A §A.4（pp. 577–578，Eq. A.7） |
| 直角與球座標散度公式及逐步消元化簡 | [▶ 49:45](https://youtu.be/daiMKHrzcow?t=2985) | §1.4.1（p. 41，Eq. 1.71） |

---

## 1. 開場更正、度規量綱分析與兩道球座標習題

[▶ 00:00](https://youtu.be/daiMKHrzcow?t=0)

### 1.1 更正 2-2 板書筆誤與度規量綱（Dimension）

- 【Q&A】有兩位眼尖的同學下課反映：上一週 2-2（第 5 集）開頭黑板寫 $d\vec{r}^{\left(1\right)}$ 的定義式時漏寫了 $dq_1$，老師立刻更正為完整形式：
  $$
  d\vec{r}^{\left(1\right)} = h_1\, dq_1\, \vec{e}_{q_1}, \qquad \left|d\vec{r}^{\left(1\right)}\right| = h_1\, dq_1
  $$
- **度規的量綱分析（Dimensional Analysis）**（[▶ 01:37](https://youtu.be/daiMKHrzcow?t=97)）：
  - 無窮小位移向量 $d\vec{r}^{\left(1\right)}, d\vec{r}^{\left(2\right)}, d\vec{r}^{\left(3\right)}$ 的量綱一律是**長度**；單位向量 $\vec{e}_{q_i}$ 無量綱。因此乘積 $h_i\, dq_i$ 必須具有長度的量綱：
    1. 若座標 $q_i$ 本身是**長度**（例如直角座標 $x, y, z$ 或球座標 $r$），則 $dq_i$ 已有長度量綱 → 度規 $h_i$ **無量綱**（如 $h_x = h_y = h_z = h_r = 1$）。
    2. 若座標 $q_i$ 是**角度**（例如球座標 $\theta, \phi$），則 $dq_i$ 無量綱 → 長度量綱必須全部落在度規 $h_i$ 上（如 $h_\theta = r$、$h_\phi = r\sin\theta$ 皆具長度量綱）。

### 1.2 兩道課堂習題：單位向量偏微分與座標奇異點

[▶ 03:08](https://youtu.be/daiMKHrzcow?t=188)

1. **習題一（球座標單位向量的 9 個偏微分）**：
   - 在三維球座標系中，三個單位向量 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 對三個座標 $r, \theta, \phi$ 共有 $3 \times 3 = 9$ 個一階偏微分（$\partial \vec{e}_i / \partial q_j$）。
   - 請先用**純幾何畫圖法**判斷哪幾個等於 $\vec{0}$，並判斷非零的那些等於什麼；最後再用**代數法**驗證幾何判斷是否正確。
   - > ⚠️ 待確認：[▶ 03:08](https://youtu.be/daiMKHrzcow?t=188) 逐字稿只唸出「這九個傢伙哪一個是零」而未唸出黑板上的符號清單，依上週 2-2/2-3 脈絡推定即為球座標單位向量對座標的 9 個偏微分 $\partial \vec{e}_i / \partial q_j$（$i, j \in \{r, \theta, \phi\}$）。
2. **習題二（座標奇異點 Singular Points）**（[▶ 03:40](https://youtu.be/daiMKHrzcow?t=220)）：
   - 在三維球座標系中，找出空間中哪些點會使三個度規 $h_r, h_\theta, h_\phi$ 中**至少有一個等於 $0$**（⚠️ 逐字稿缺字：`03:40` 原字幕記作「至少有一個不等於 0」，依緊接著 `04:11` 直角座標對照句「至少有一個會等於零」與奇異點定義，顯然應為「**等於 $0$**」）。這樣的點稱為該座標系的**奇異點（singular points）**，思考這些點會出什麼問題；並順便檢查直角座標系有沒有奇異點。

> 以下**不是逐字稿內容**，是依球座標與直角座標度規公式推論的習題二解答：
> - 球座標度規為 $\left(h_r, h_\theta, h_\phi\right) = \left(1, r, r\sin\theta\right)$。令任一項為 $0$：$h_\theta = 0 \implies r = 0$（原點）；$h_\phi = 0 \implies r = 0$ 或 $\sin\theta = 0$（即 $\theta = 0, \pi$，整條 $z$ 軸）。在這些奇異點上，座標表示不唯一（例如在 $z$ 軸上 $\phi$ 沒有定義、$\vec{e}_\phi$ 方向不定），且梯度／散度公式中出現除以 $h_i = 0$ 的發散。
> - 直角座標度規為 $h_x = h_y = h_z = 1$，處處非零，因此**全三維空間完全沒有奇異點**。

---

## 2. 純量場的梯度（Gradient）$\nabla T$

[▶ 04:44](https://youtu.be/daiMKHrzcow?t=284)

純量場取梯度，結果是一個**向量場**。

### 2.1 座標無關定義與「凍結時間 $t$」原則

[▶ 05:14](https://youtu.be/daiMKHrzcow?t=314)

考慮一般的（可能時變、也可能是靜場的）純量場 $T\left(\vec{r}, t\right)$。

- **凍結時間 $t$ 原則**（[▶ 06:24](https://youtu.be/daiMKHrzcow?t=384)）：
  - 由於 $\nabla$ 算符只對**空間座標**取一次偏微分，從頭到尾不關時間 $t$ 的事，因此在定義梯度、散度與旋度時，一律先**把時間 $t$ 固定（凍結）在某一個特定時刻**（例如上午 7 點或下午 4 點），讓 $t$ 暫時成為旁觀者，使 $T$ 退化為三元空間函數。
  - 算完梯度後再「放時間 $t$ 自由」：若原本是時變純量場，取梯度後仍是時變向量場；原本是靜純量場，取梯度後仍是靜向量場（[▶ 16:53](https://youtu.be/daiMKHrzcow?t=1013)）。
- **梯度定義式（座標無關，一般座標系皆成立）**：
  $$
  dT \equiv \nabla T \cdot d\vec{r}
  $$
  其中 $dT$ 是移動無窮小位移 $d\vec{r}$ 所對應的函數微分變化量，內積是在**同一個空間點、同一個時刻**下取的。
- **為何 $\nabla T$ 是向量場？**（[▶ 11:11](https://youtu.be/daiMKHrzcow?t=671)）：$d\vec{r}$ 是長度趨近於 $0^+$ 的無窮小位移向量，上面只包含空間中一個點；因此上式在該點唯一決定一個向量 $\nabla T$。對空間中每一點皆可如此定義，故 $\nabla T$ 是一個向量場。

### 2.2 一般正交座標系中的梯度推導與算符寫法

[▶ 07:56](https://youtu.be/daiMKHrzcow?t=476)

1. **寫出等號左邊 $dT$**：凍結時間 $t$ 後，$T = T\left(q_1, q_2, q_3\right)$ 為三元函數，由全微分公式：
   $$
   dT = \frac{\partial T}{\partial q_1}\,dq_1 + \frac{\partial T}{\partial q_2}\,dq_2 + \frac{\partial T}{\partial q_3}\,dq_3
   $$
2. **寫出等號右邊 $\nabla T \cdot d\vec{r}$**：
   - 在一般正交座標系中，設待求向量場 $\nabla T$ 的三個分量為：
     $$
     \nabla T = \left(\nabla T\right)_1 \vec{e}_{q_1} + \left(\nabla T\right)_2 \vec{e}_{q_2} + \left(\nabla T\right)_3 \vec{e}_{q_3}
     $$
   - 代入線段元 $d\vec{r} = h_1\,dq_1\,\vec{e}_{q_1} + h_2\,dq_2\,\vec{e}_{q_2} + h_3\,dq_3\,\vec{e}_{q_3}$。
   - **關鍵一步（用到歸一正交性）**（[▶ 09:38](https://youtu.be/daiMKHrzcow?t=578)）：利用 $\vec{e}_{q_i} \cdot \vec{e}_{q_j} = \delta_{ij}$ 消去所有交叉項（若是非正交座標系就會多出交叉項而變得非常討厭！）：
     $$
     \nabla T \cdot d\vec{r} = \left(\nabla T\right)_1 h_1\,dq_1 + \left(\nabla T\right)_2 h_2\,dq_2 + \left(\nabla T\right)_3 h_3\,dq_3
     $$
3. **比較獨立微分元係數**（[▶ 12:12](https://youtu.be/daiMKHrzcow?t=732)）：
   - 令左右兩邊相等：
     $$
     \frac{\partial T}{\partial q_1}\,dq_1 + \frac{\partial T}{\partial q_2}\,dq_2 + \frac{\partial T}{\partial q_3}\,dq_3 = \left(\nabla T\right)_1 h_1\,dq_1 + \left(\nabla T\right)_2 h_2\,dq_2 + \left(\nabla T\right)_3 h_3\,dq_3
     $$
   - 因 $q_1, q_2, q_3$ 為三個相互獨立的座標變數，可各自獨立任意變化，故 $dq_1, dq_2, dq_3$ 前的係數必須各自相等；又在非奇異點處 $h_i \neq 0$，可除到分母：
     $$
     \left(\nabla T\right)_1 = \frac{1}{h_1}\frac{\partial T}{\partial q_1},\qquad \left(\nabla T\right)_2 = \frac{1}{h_2}\frac{\partial T}{\partial q_2},\qquad \left(\nabla T\right)_3 = \frac{1}{h_3}\frac{\partial T}{\partial q_3}
     $$
4. **一般正交座標系梯度通式**（[▶ 13:45](https://youtu.be/daiMKHrzcow?t=825)）：
   $$
   \nabla T = \frac{1}{h_1}\frac{\partial T}{\partial q_1}\,\vec{e}_{q_1} + \frac{1}{h_2}\frac{\partial T}{\partial q_2}\,\vec{e}_{q_2} + \frac{1}{h_3}\frac{\partial T}{\partial q_3}\,\vec{e}_{q_3}
   $$
   - **老師強烈推薦初學者的算符寫法**（[▶ 14:17](https://youtu.be/daiMKHrzcow?t=857)）：將純量場 $T$ 抽到最右邊，寫作
     $$
     \nabla T = \left(\frac{\vec{e}_{q_1}}{h_1}\frac{\partial}{\partial q_1} + \frac{\vec{e}_{q_2}}{h_2}\frac{\partial}{\partial q_2} + \frac{\vec{e}_{q_3}}{h_3}\frac{\partial}{\partial q_3}\right) T
     $$
     視覺上能清楚凸顯「$\nabla$ 是一個**向右作用的線性向量微分算符**」，有助於建立正確觀念。

### 2.3 特例（直角、球座標）與幾何直覺（「梯子的斜度」）

[▶ 15:49](https://youtu.be/daiMKHrzcow?t=949)

- **三維直角座標系**（$h_x = h_y = h_z = 1$）：
  $$
  \nabla T = \left(\vec{e}_x\frac{\partial}{\partial x} + \vec{e}_y\frac{\partial}{\partial y} + \vec{e}_z\frac{\partial}{\partial z}\right) T = \frac{\partial T}{\partial x}\,\vec{e}_x + \frac{\partial T}{\partial y}\,\vec{e}_y + \frac{\partial T}{\partial z}\,\vec{e}_z
  $$
- **三維球座標系**（$h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$）：
  $$
  \nabla T = \left(\vec{e}_r\frac{\partial}{\partial r} + \frac{\vec{e}_\theta}{r}\frac{\partial}{\partial \theta} + \frac{\vec{e}_\phi}{r\sin\theta}\frac{\partial}{\partial \phi}\right) T = \frac{\partial T}{\partial r}\,\vec{e}_r + \frac{1}{r}\frac{\partial T}{\partial \theta}\,\vec{e}_\theta + \frac{1}{r\sin\theta}\frac{\partial T}{\partial \phi}\,\vec{e}_\phi
  $$
- **三維圓柱座標系**：留給同學自行代入 $h_i$ 寫出（【課本補充】Griffiths §1.4.2 p. 44 記圓柱半徑為 $s$，度規 $\left(1, s, 1\right)$）。

#### 幾何直覺（「梯子的斜度」）（[▶ 21:30](https://youtu.be/daiMKHrzcow?t=1290)）
- 【口頭】「梯度」字面上就是架在牆邊的**梯子有多斜**（高度差 $\div$ 水平距離）。對一元函數 $y\left(x\right)$，切線斜率就是 $dy / dx$。
- 推廣到三元函數 $T\left(q_1, q_2, q_3\right)$ 時多了方向性：$dT = \nabla T \cdot d\vec{r} = \left|\nabla T\right|\left|d\vec{r}\right|\cos\theta$。
- 由此立即可見（回顧初等物數與 Griffiths §1.2.2 p. 14）：在空間中任一點，**$\nabla T$ 的方向必與過該點的等值面（$T = \text{const}$）垂直**，且指向 **$T$ 數值增加最快的方向**，其大小 $\left|\nabla T\right|$ 即該方向上的最大變化率。

---

## 3. 向量場的散度（Divergence）$\nabla \cdot \vec{V}$

[▶ 26:49](https://youtu.be/daiMKHrzcow?t=1609)

向量場取散度，結果是一個**純量場**。

### 3.1 $\nabla$ 算符的雙重身分與座標無關定義

[▶ 27:20](https://youtu.be/daiMKHrzcow?t=1640)

- **$\nabla$ 算符的雙重身分**：一方面它本身是**向量場**，另一方面它的三個分量各自是對空間座標取一次偏微分的**線性算符**。將它與向量場 $\vec{V}\left(\vec{r}, t\right)$（同樣先凍結時間 $t$）取內積，記作 $\nabla \cdot \vec{V}$。
- **散度的座標無關定義式**（[▶ 28:23](https://youtu.be/daiMKHrzcow?t=1703)）：
  $$
  \nabla \cdot \vec{V} \equiv \frac{\displaystyle\oint_{S = \partial\left(dV\right)} \vec{V} \cdot d\vec{A}}{dV}
  $$
  各符號意義：
  - **分母 $dV$**：不是有限的 $\Delta V$，而是三條邊長皆為 $0^+$ 的**無窮小體積元**（在一般正交座標系中形狀為無窮小長方體），體積為 $\left(0^+\right)^3$ 階，無窮小到**只包含空間中一個點**。因此比值直接給出該點上的純量數值，遍及全空間即構成一個純量場。
  - **分子 $\oint_{S} \vec{V}\cdot d\vec{A}$**：包住 $dV$ 的**封閉邊界面 $S$** 上的總通量（面積分）。老師沿用拓樸邊界記號，將體積元 $dV$ 的邊界曲面記作 $S = \partial\left(dV\right)$；在正交座標系下，$S$ 由無窮小長方體的**六個面**（上、下、左、右、前、後）組成，每個面面積為 $\left(0^+\right)^2$ 階，且所有 $d\vec{A}$ 的方向一律取**相對於 $dV$ 的外法線方向（outward normal）**。

### 3.2 一般正交座標系中的六面通量推導（示範上、下兩面）

[▶ 34:36](https://youtu.be/daiMKHrzcow?t=2076)

將無窮小長方體的六個面依座標軸分成三對：（上、下）、（左、右）、（前、後）。老師詳細示範**上、下這一對**（兩面皆平躺在 $q_1\text{–}q_2$ 座標面中，分別位於座標 $q_3 + dq_3$ 與 $q_3$ 處）：

- **關鍵陷阱提醒**（[▶ 37:11](https://youtu.be/daiMKHrzcow?t=2231)）：現在是**一般正交座標系**（未必是直角座標），度規 $h_1, h_2$ 是**純量場**，因此「上面（$q_3 + dq_3$）」與「下面（$q_3$）」所取到的 $h_1, h_2$ 數值**未必相同**，必須明確標出取值位置！

將向量場展開為 $\vec{V} = V_1\vec{e}_{q_1} + V_2\vec{e}_{q_2} + V_3\vec{e}_{q_3}$（其中 $V_1, V_2, V_3$ 皆為 $q_1, q_2, q_3$ 的函數，$t$ 暫時凍結）：

1. **上面（位於 $q_3 + dq_3$，外法線方向為 $+\vec{e}_{q_3}$）**（[▶ 39:48](https://youtu.be/daiMKHrzcow?t=2388)）：
   $$
   d\vec{A}_{\text{上}} = +\vec{e}_{q_3}\,\left.\left(h_1 h_2\right)\right|_{q_3+dq_3} dq_1\, dq_2
   $$
   利用歸一正交性（$\vec{e}_{q_3}\cdot\vec{e}_{q_1} = \vec{e}_{q_3}\cdot\vec{e}_{q_2} = 0,\ \vec{e}_{q_3}\cdot\vec{e}_{q_3} = 1$）與該面上的 $\vec{V}$ 取內積：
   $$
   \left(\vec{V} \cdot d\vec{A}\right)_{\text{上}} = \left.\left(h_1 h_2 V_3\right)\right|_{q_3 + dq_3}\, dq_1\, dq_2
   $$
   （注意 $h_1, h_2$ 與 $V_3$ **全都在 $q_3 + dq_3$ 處取值**。）

2. **下面（位於 $q_3$，外法線方向為 $-\vec{e}_{q_3}$）**（[▶ 42:23](https://youtu.be/daiMKHrzcow?t=2543)）：
   $$
   d\vec{A}_{\text{下}} = -\vec{e}_{q_3}\,\left.\left(h_1 h_2\right)\right|_{q_3} dq_1\, dq_2
   $$
   取內積（$h_1, h_2, V_3$ 全在 $q_3$ 處取值）：
   $$
   \left(\vec{V} \cdot d\vec{A}\right)_{\text{下}} = -\left.\left(h_1 h_2 V_3\right)\right|_{q_3}\, dq_1\, dq_2
   $$

3. **上、下兩面相加**（[▶ 43:25](https://youtu.be/daiMKHrzcow?t=2605)）：
   一正一負產生相減效應。把乘積 $\left(h_1 h_2 V_3\right)$ **不分彼此地視為一個整體的三元函數**，依偏微分定義 $f\left(q_3 + dq_3\right) - f\left(q_3\right) = \dfrac{\partial f}{\partial q_3}\,dq_3$：
   $$
   \begin{aligned}
   \left(\vec{V}\cdot d\vec{A}\right)_{\text{上}} + \left(\vec{V}\cdot d\vec{A}\right)_{\text{下}}
   &= \left[\left.\left(h_1 h_2 V_3\right)\right|_{q_3 + dq_3} - \left.\left(h_1 h_2 V_3\right)\right|_{q_3}\right] dq_1\, dq_2 \\
   &= \frac{\partial}{\partial q_3}\left(h_1 h_2 V_3\right) dq_1\, dq_2\, dq_3
   \end{aligned}
   $$
   （這正是為何一般正交座標系中 $h_1 h_2$ 必須留在偏微分裡面一起微分的原因！）

4. **類推其餘兩對並除以分母 $dV$**（[▶ 46:04](https://youtu.be/daiMKHrzcow?t=2764)）：
   - 另兩對（左＋右、前＋後）依循環對稱分別給出 $\dfrac{\partial}{\partial q_1}\left(h_2 h_3 V_1\right)dq_1\,dq_2\,dq_3$ 與 $\dfrac{\partial}{\partial q_2}\left(h_3 h_1 V_2\right)dq_1\,dq_2\,dq_3$。
   - 六面總通量相加後，除以體積元 $dV = h_1 h_2 h_3\, dq_1\, dq_2\, dq_3$，分子分母的 $dq_1\,dq_2\,dq_3$ 剛好消去。

### 3.3 一般正交座標系散度通式與球座標系化簡

[▶ 49:12](https://youtu.be/daiMKHrzcow?t=2952)

- **一般正交座標系散度通式**：
  $$
  \nabla \cdot \vec{V} = \frac{1}{h_1 h_2 h_3}\left[\frac{\partial}{\partial q_1}\left(h_2 h_3 V_1\right) + \frac{\partial}{\partial q_2}\left(h_3 h_1 V_2\right) + \frac{\partial}{\partial q_3}\left(h_1 h_2 V_3\right)\right]
  $$
- **特例一：三維直角座標系**（$h_x = h_y = h_z = 1$）：
  $$
  \nabla \cdot \vec{V} = \frac{\partial V_x}{\partial x} + \frac{\partial V_y}{\partial y} + \frac{\partial V_z}{\partial z}
  $$
- **特例二：三維球座標系**（$h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$，分量為 $V_r, V_\theta, V_\phi$）：
  1. 先直接套通式（[▶ 49:45](https://youtu.be/daiMKHrzcow?t=2985)）：
     $$
     \nabla \cdot \vec{V} = \frac{1}{r^2\sin\theta}\left[\frac{\partial}{\partial r}\left(r^2\sin\theta\,V_r\right) + \frac{\partial}{\partial \theta}\left(r\sin\theta\,V_\theta\right) + \frac{\partial}{\partial \phi}\left(r\,V_\phi\right)\right]
     $$
  2. **逐步提出對該偏微而言為常數的因子並與分母約分**（[▶ 51:18](https://youtu.be/daiMKHrzcow?t=3078)）：
     - 第一項（對 $r$ 偏微，固定 $\theta, \phi$）：$\sin\theta$ 是常數 → 提出與分母 $\sin\theta$ 消去，留 $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2 V_r\right)$。
     - 第二項（對 $\theta$ 偏微，固定 $r, \phi$）：$r$ 是常數 → 提出與分母 $r^2$ 消去一個 $r$，留 $\dfrac{1}{r\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\,V_\theta\right)$。
     - 第三項（對 $\phi$ 偏微，固定 $r, \theta$）：$r$ 是常數 → 提出與分母 $r^2$ 消去一個 $r$，留 $\dfrac{1}{r\sin\theta}\dfrac{\partial V_\phi}{\partial \phi}$。
  3. **球座標系散度標準式**：
     $$
     \nabla \cdot \vec{V} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 V_r\right) + \frac{1}{r\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\,V_\theta\right) + \frac{1}{r\sin\theta}\frac{\partial V_\phi}{\partial \phi}
     $$
- **特例三：三維圓柱座標系**：留給同學自行套通式與化簡（【課本補充】Griffiths §1.4.2 p. 44 Eq. 1.83：$\nabla\cdot\vec{V} = \frac{1}{s}\frac{\partial}{\partial s}\left(s V_s\right) + \frac{1}{s}\frac{\partial V_\phi}{\partial \phi} + \frac{\partial V_z}{\partial z}$）。

---

## 4. 一頁速查表

| 運算 | 座標無關定義 | 一般正交座標系通式 | 推導關鍵一步 |
|---|---|---|---|
| **純量場梯度 $\nabla T$**（純量場 → 向量場） | $dT \equiv \nabla T \cdot d\vec{r}$（凍結 $t$） | $\nabla T = \left(\dfrac{\vec{e}_{q_1}}{h_1}\dfrac{\partial}{\partial q_1} + \dfrac{\vec{e}_{q_2}}{h_2}\dfrac{\partial}{\partial q_2} + \dfrac{\vec{e}_{q_3}}{h_3}\dfrac{\partial}{\partial q_3}\right)T$ | 展開全微分 $dT = \sum \frac{\partial T}{\partial q_i}dq_i$，用正交基底算出 $\nabla T\cdot d\vec{r} = \sum \left(\nabla T\right)_i h_i dq_i$，比較獨立 $dq_i$ 係數 |
| **向量場散度 $\nabla\cdot\vec{V}$**（向量場 → 純量場） | $\nabla\cdot\vec{V} \equiv \dfrac{\oint_{\partial\left(dV\right)} \vec{V}\cdot d\vec{A}}{dV}$（凍結 $t$） | $\nabla\cdot\vec{V} = \dfrac{1}{h_1 h_2 h_3}\left[\dfrac{\partial\left(h_2 h_3 V_1\right)}{\partial q_1} + \dfrac{\partial\left(h_3 h_1 V_2\right)}{\partial q_2} + \dfrac{\partial\left(h_1 h_2 V_3\right)}{\partial q_3}\right]$ | 六面外法線通量成三對抵消；度規 $h_i$ 為純量場，須與 $V_k$ 綁成整體一起對座標偏微 |

### 球座標系常用公式（$h_r=1,\ h_\theta=r,\ h_\phi=r\sin\theta$）

- **梯度**：$\nabla T = \dfrac{\partial T}{\partial r}\,\vec{e}_r + \dfrac{1}{r}\dfrac{\partial T}{\partial \theta}\,\vec{e}_\theta + \dfrac{1}{r\sin\theta}\dfrac{\partial T}{\partial \phi}\,\vec{e}_\phi$
- **散度**：$\nabla \cdot \vec{V} = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2 V_r\right) + \dfrac{1}{r\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\,V_\theta\right) + \dfrac{1}{r\sin\theta}\dfrac{\partial V_\phi}{\partial \phi}$

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一般正交座標系算符推導思路（無窮小微元定義） | 第 008 集（3-2 旋度 $\nabla \times \vec{V}$：以無窮小迴路線積分密度定義並導出通式） |
| 散度的無窮小封閉面通量密度定義 | 第 010 集（4-1 散度定理／高斯定理：將無窮多相鄰體積元拼合使內部面通量兩兩抵消） |
| 球座標梯度與散度標準式 | 靜電學高斯定律微分形式 $\nabla\cdot\vec{E} = \rho/\epsilon_0$、$\vec{E} = -\nabla V$（第 019–024 集）與球座標 Laplace 方程（第 040 集） |
| 球座標奇異點（原點 $r=0$） | 第 014 集（三維 Dirac Delta 函數與 $\nabla\cdot\left(\vec{e}_r / r^2\right) = 4\pi\delta^3\left(\vec{r}\right)$） |

---

## 附：本集一句話總結

> **凍結時間後，梯度以全微分 $dT = \nabla T \cdot d\vec{r}$ 定義、散度以無窮小體積元邊界通量密度定義；在一般正交座標系中，切記度規 $h_i$ 是隨位置變化的純量場，因此算散度時必須與向量分量綁在一起偏微。**

---

## ⚠️ 待確認清單

1. [▶ 03:08](https://youtu.be/daiMKHrzcow?t=188) 習題一逐字稿僅唸「這九個傢伙哪一個是零」而未逐一唸出符號，依上下文推定為三維球座標單位向量 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 對 $r, \theta, \phi$ 的 9 個偏微分 $\partial\vec{e}_i/\partial q_j$，需核對板書畫面確認。

---

*筆記依據中興大學物理系「電磁學（一）」3-1 錄影逐字稿（whisper large-v3-turbo，54:09）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.2–1.2.4、Appendix A §A.3–A.4 整理。*

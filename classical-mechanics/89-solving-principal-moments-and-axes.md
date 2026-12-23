---
course: 理論力學（二）（中興大學物理系，林立）
episode: 89
lecture: 14-1（求解轉動慣量之主值和主軸方向）
date: —
video: https://youtu.be/oRrIL4P4lFI
notes: 課本 `Thornton & Marion` Ch. 11 §11.5 Example 11.5 (pp. 426–428), §11.6 (pp. 428–432), §11.7 Example 11.7 (pp. 434–435)
---

# 第 89 集 · 14-1：求解轉動慣量之主值和主軸方向 [▶ 影片](https://youtu.be/oRrIL4P4lFI)

← 上一集：[88](88-principal-moments-and-principal-axes-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[90](90-three-euler-angles.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 89 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:48，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.5 Example 11.5 (pp. 426–428), §11.6 (pp. 428–432), §11.7 Example 11.7 (pp. 434–435)
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「質心」聽成「直心／執行／之心／直芯」、「轉動慣量」聽成「轉動貫量／光量／斷量」、「主值」聽成「主持／主職／阻值」、「主軸」聽成「助軸／助紂／主族／駐軸／阻軸」、「實對稱」聽成「十對稱／十對層」、「Hermitian（厄米特）」聽成「厄米特／阿密特／惡密特」、「正交方陣」聽成「正招方正」、「平移」聽成「平與／平儀」、「平行軸定理」聽成「平行周定理／平行周徑里」、「$\rho$」聽成「R」、「$Mb^2$」聽成「NB平方」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集先實戰求解第 85 集的兩個正立方體例題：(1) **頂角為原點**時算出三個主值 $\frac{1}{6}Mb^2, \frac{11}{12}Mb^2, \frac{11}{12}Mb^2$（**二重根**），完整示範如何處理重根對應的 2 維本徵平面，同時回答第 88 集的思考題；(2) **質心為原點**時 $I = \frac{1}{6}Mb^2\mathbf{1}$（**三重根**），證明任意旋轉後的斜軸竟然全都是主軸！最後推導並說明**平行軸定理（parallel-axis theorem）**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 例題一：正立方體（頂角原點）求主值與主軸](#1-例題一正立方體頂角原點求主值與主軸)
- [2. 實對稱與轉動慣量方陣的五項性質](#2-實對稱與轉動慣量方陣的五項性質)
- [3. 解出主軸方向與回答上集思考問題](#3-解出主軸方向與回答上集思考問題)
- [4. 例題二：正立方體（質心原點）的驚人性質與語病修正](#4-例題二正立方體質心原點的驚人性質與語病修正)
- [5. 平行軸定理](#5-平行軸定理)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 例題一：均勻立方體（頂角原點）解行列式求主值 | [▶ 00:31](https://youtu.be/oRrIL4P4lFI?t=31) | Example 11.5, Eqs. (11.40)–(11.41) (pp. 426–427) |
| 統整 Hermitian／實對稱與轉動慣量特有性質（半正定、三角不等式） | [▶ 06:38](https://youtu.be/oRrIL4P4lFI?t=398) | §11.5, §11.7 |
| 求 $\lambda_1 = \frac{1}{6}Mb^2$ 主軸並回答第 88 集思考題 | [▶ 10:46](https://youtu.be/oRrIL4P4lFI?t=646) | Example 11.5 (p. 428) |
| 處理二重根 $\lambda_2 = \lambda_3 = \frac{11}{12}Mb^2$ 的兩組正交主軸 | [▶ 17:04](https://youtu.be/oRrIL4P4lFI?t=1024) | Example 11.5 (p. 428) |
| 例題二：質心原點 $I = \frac{1}{6}Mb^2\mathbf{1}$ 任意旋轉皆為主軸 | [▶ 25:04](https://youtu.be/oRrIL4P4lFI?t=1504) | Example 11.7 (pp. 434–435) |
| 修正口頭語病：關鍵是「質量分布對稱」而非僅「形狀對稱」 | [▶ 34:25](https://youtu.be/oRrIL4P4lFI?t=2065) | — |
| 平行軸定理（純平移座標系與質心特例） | [▶ 37:34](https://youtu.be/oRrIL4P4lFI?t=2254) | §11.6, Fig. 11-6, Eqs. (11.43)–(11.49) (pp. 428–430) |

---

## 1. 例題一：正立方體（頂角原點）求主值與主軸

[▶ 00:31](https://youtu.be/oRrIL4P4lFI?t=31)

延續第 85 集例題一：邊長 $b$、密度均勻 $\rho = \text{常數}$（總質量 $M = \rho b^3$）的正立方體，原點 $O$ 選在其中一個頂角（因其為剛體上的一點，各點到 $O$ 距離恆不變，故算相對於 $O$ 的 $\overleftrightarrow{I}$ 與 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 皆有意義，只是該 $\vec L$ 非內角動量）。先前已算出：

$$
\overleftrightarrow{I} \ \longrightarrow\ M b^2 \begin{pmatrix}\frac{2}{3} & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{2}{3} & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & \frac{2}{3}\end{pmatrix}
$$

計算本徵值時，先把公因子 $M b^2$ 暫放一旁，最後再乘回使量綱正確（課本 Example 11.5, Eq. (11.40), pp. 426–427）：

$$
\begin{vmatrix}\frac{2}{3} - \lambda & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{2}{3} - \lambda & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & \frac{2}{3} - \lambda\end{vmatrix} = 0
$$

**巧算行列式（不要直接硬展開）** [▶ 03:36](https://youtu.be/oRrIL4P4lFI?t=216)：

1. 將第 2 列乘以 $\left(-1\right)$ 加到第 3 列（行列式不變），製造一個 $0$：

   $$
   \begin{vmatrix}\frac{2}{3} - \lambda & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{2}{3} - \lambda & -\frac{1}{4} \\ 0 & \lambda - \frac{11}{12} & \frac{11}{12} - \lambda\end{vmatrix} = 0
   $$

2. 從第 3 列提出公因式 $\left(\lambda - \frac{11}{12}\right)$，再對第 3 列展開：

   $$
   \begin{aligned}
   \left(\lambda - \frac{11}{12}\right)\begin{vmatrix}\frac{2}{3} - \lambda & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{2}{3} - \lambda & -\frac{1}{4} \\ 0 & 1 & -1\end{vmatrix}
   &= \left(\lambda - \frac{11}{12}\right)\left\{\left(\frac{2}{3} - \lambda\right)\left(\lambda - \frac{5}{12}\right) + \frac{1}{4}\left[\frac{1}{4} - \left(-\frac{1}{4}\right)\right]\right\} \\
   &= \left(\lambda - \frac{11}{12}\right)\left(-\lambda^2 + \frac{13}{12}\lambda - \frac{5}{18} + \frac{1}{8}\right) \\
   &= -\left(\lambda - \frac{11}{12}\right)\left(\lambda^2 - \frac{13}{12}\lambda + \frac{11}{72}\right) \\
   &= -\left(\lambda - \frac{11}{12}\right)\left(\lambda - \frac{1}{6}\right)\left(\lambda - \frac{11}{12}\right) = 0
   \end{aligned}
   $$

乘回公因子 $M b^2$，得三個主值（課本 Eq. (11.41), p. 427）：

$$
\boxed{\lambda_1 = \frac{1}{6} M b^2, \qquad \lambda_2 = \lambda_3 = \frac{11}{12} M b^2 \quad\text{（二重根）}}
$$

---

## 2. 實對稱與轉動慣量方陣的五項性質

[▶ 06:38](https://youtu.be/oRrIL4P4lFI?t=398)

老師藉此題統整了兩層性質：

### 2.1 所有 Hermitian 方陣（含實對稱方陣）的共通性質
1. 所有本徵值皆為**實數**。
2. 對應於**不同本徵值**的本徵向量必定**相互正交**（注意：重根之間定理未自動保證正交，需進一步檢視）。
3. 可以證明：所有本徵向量合起來必定能組成一組**可正交化的完備基底**（因此 $k$ 重根一定對應 $k$ 個線性獨立的本徵方向；證明見老師《物理數學（四）》教學影片）。

### 2.2 剛體轉動慣量方陣特有的額外性質
4. **半正定（positive semidefinite）**：所有主值皆滿足 $I_1, I_2, I_3 \ge 0$。
5. **三角不等式（triangle inequality）**：三個主值中任兩者之和必大於等於第三者：

   $$
   I_1 + I_2 \ge I_3, \qquad I_2 + I_3 \ge I_1, \qquad I_3 + I_1 \ge I_2
   $$

   【口頭】老師提醒這是課本的一道習題，並說「觀念清楚的話，一個等式就打死，不需要複雜推導」[▶ 10:15](https://youtu.be/oRrIL4P4lFI?t=615)，在後段講平行軸定理時還再次提示：無論哪個座標軸，$I_{ij}$ 的定義形式都一樣 [▶ 49:15](https://youtu.be/oRrIL4P4lFI?t=2955)。

> 以下**不是逐字稿內容**，是依主軸座標系下 $I_i$ 的定義式推論的「一行證明」：
>
> 在主軸座標系下，$I_1 = \sum_\alpha m_\alpha\left(x_{\alpha 2}^2 + x_{\alpha 3}^2\right)$、$I_2 = \sum_\alpha m_\alpha\left(x_{\alpha 1}^2 + x_{\alpha 3}^2\right)$、$I_3 = \sum_\alpha m_\alpha\left(x_{\alpha 1}^2 + x_{\alpha 2}^2\right)$，因此直接相加即得：
> $$
> I_1 + I_2 = \sum_\alpha m_\alpha\left(x_{\alpha 1}^2 + x_{\alpha 2}^2 + 2 x_{\alpha 3}^2\right) = I_3 + 2\sum_\alpha m_\alpha x_{\alpha 3}^2 \ge I_3
> $$
> 其餘兩式同理（等號成立當且僅當所有質量都落在 $x_3 = 0$ 平面內，即平面薄板剛體的垂直軸定理）。

---

## 3. 解出主軸方向與回答上集思考問題

### 3.1 解第一個主值 $\lambda_1 = \frac{1}{6} M b^2$ 的主軸方向

[▶ 10:46](https://youtu.be/oRrIL4P4lFI?t=646)

將 $\lambda = \frac{1}{6}$（消去 $M b^2$）代回 $\left(I - \lambda\mathbf{1}\right)\begin{pmatrix}a_1 \\ b_1 \\ c_1\end{pmatrix} = \vec 0$：

$$
\begin{pmatrix}\frac{1}{2} & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{1}{2} & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & \frac{1}{2}\end{pmatrix}\begin{pmatrix}a_1 \\ b_1 \\ c_1\end{pmatrix} = \begin{pmatrix}0 \\ 0 \\ 0\end{pmatrix}
$$

展開為三條方程：

$$
\begin{aligned}
\frac{1}{2}a_1 - \frac{1}{4}b_1 - \frac{1}{4}c_1 &= 0 \qquad \text{(i)} \\
-\frac{1}{4}a_1 + \frac{1}{2}b_1 - \frac{1}{4}c_1 &= 0 \qquad \text{(ii)} \\
-\frac{1}{4}a_1 - \frac{1}{4}b_1 + \frac{1}{2}c_1 &= 0 \qquad \text{(iii)}
\end{aligned}
$$

- **回答第 88 集的思考問題（為何 3 條方程只能解出比值？）** [▶ 12:52](https://youtu.be/oRrIL4P4lFI?t=772)：
  仔細觀察可見 $\text{(i)} + \text{(ii)} = -\text{(iii)}$！也就是說第 (iii) 式完全可由前兩式推得，是「假的」限制條件，沒有提供任何新資訊。真正有效的限制條件只有 **2 個**，因此實際自由度是 $3 - 2 = 1$，只能解出比值 $a_1 : b_1 : c_1$。
- **老師進一步追問** [▶ 14:57](https://youtu.be/oRrIL4P4lFI?t=897)：「那**為什麼**這三個式子裡剛好只有兩個是真正有效的限制條件？」（留作新思考題；解答見[第 88 集 §6](88-principal-moments-and-principal-axes-continued.md#6-老師的思考問題)：因為 $\lambda$ 正是使係數行列式 $\det = 0$ 的根！）

由 $\text{(i)} - \text{(ii)}$ 得 $\frac{3}{4}a_1 - \frac{3}{4}b_1 = 0 \implies a_1 = b_1$；由 $\text{(i)} + \frac{1}{2}\text{(ii)}$ 得 $\frac{3}{8}a_1 - \frac{3}{8}c_1 = 0 \implies a_1 = c_1$。故 $a_1 : b_1 : c_1 = 1 : 1 : 1$，歸一化為單位向量：

$$
\boxed{\hat n_1 = \frac{1}{\sqrt{3}}\left(\hat e_1 + \hat e_2 + \hat e_3\right)}
$$

幾何上就是從頂角 $O$ 穿過正立方體對角頂點的**體對角線（斜對角線）**方向！

### 3.2 解二重根 $\lambda_2 = \lambda_3 = \frac{11}{12} M b^2$ 的主軸方向

[▶ 17:04](https://youtu.be/oRrIL4P4lFI?t=1024)

將 $\lambda = \frac{11}{12}$ 代回（注意 $\frac{2}{3} - \frac{11}{12} = -\frac{1}{4}$）：

$$
\begin{pmatrix}-\frac{1}{4} & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & -\frac{1}{4}\end{pmatrix}\begin{pmatrix}a \\ b \\ c\end{pmatrix} = \begin{pmatrix}0 \\ 0 \\ 0\end{pmatrix}
$$

三條方程竟然長得**一模一樣**，全部退化為單一條方程：

$$
a + b + c = 0
$$

- 真正有效的限制條件只有 **1 個**，故自由度為 $3 - 1 = 2$——這代表整個與 $\left(1, 1, 1\right)$ 垂直的**二維平面**內的**任意**向量都是本徵向量！這印證了二重根確實保證對應 2 個線性獨立的主軸方向，且每一個都自動與 $\hat n_1 = \frac{1}{\sqrt{3}}\left(1, 1, 1\right)$ 正交（因為 $1\cdot a + 1\cdot b + 1\cdot c = 0$）。
- 在此平面內可任意選取一組相互正交的主軸方向，例如老師選取 [▶ 21:52](https://youtu.be/oRrIL4P4lFI?t=1312)：
  - $\left(a_2, b_2, c_2\right) = \left(1, -1, 0\right)$（歸一化：$\hat n_2 = \frac{1}{\sqrt{2}}\left(\hat e_1 - \hat e_2\right)$）
  - $\left(a_3, b_3, c_3\right) = \left(1, 1, -2\right)$（歸一化：$\hat n_3 = \frac{1}{\sqrt{6}}\left(\hat e_1 + \hat e_2 - 2\hat e_3\right)$）

  （驗證正交性：$\left(1,-1,0\right)\cdot\left(1,1,-2\right) = 1 - 1 + 0 = 0$，三軸兩兩正交！）

---

## 4. 例題二：正立方體（質心原點）的驚人性質與語病修正

[▶ 25:04](https://youtu.be/oRrIL4P4lFI?t=1504)

### 4.1 徹底對角化：斜著轉的軸竟然也全是主軸！

將同一個均勻正立方體的原點移到**質心**，沿垂直三個面的軸已算得（老師這裡直接使用正確係數 $\frac{1}{6} M b^2$，對應課本 Example 11.7, pp. 434–435）：

$$
I = \frac{1}{6} M b^2 \begin{pmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{pmatrix} = \left(\frac{1}{6} M b^2\right)\mathbf{1}
$$

這是**三重根**（三個主值全相等）。現在保持原點在質心，故意把座標軸**亂七八糟地斜轉**一個任意旋轉 $\lambda$（視覺上完全破壞與立方體稜角的對齊），套用第 87 集的張量變換公式 $I' = \lambda^T I \lambda$（或 $\lambda I \lambda^T$）：

$$
I' = \lambda^T \left(\frac{1}{6} M b^2\,\mathbf{1}\right)\lambda = \frac{1}{6} M b^2 \left(\lambda^T \lambda\right) = \frac{1}{6} M b^2\,\mathbf{1}
$$

（因單位矩陣與任何方陣相乘皆等於對方，且 $\lambda$ 為正交方陣滿足 $\lambda^T\lambda = \mathbf{1}$。）

**驚人的結論（「不可思議！！」）** [▶ 30:47](https://youtu.be/oRrIL4P4lFI?t=1847)：雖然正立方體有稜有角、看起來對稱性略遜於正圓球體，但在質心原點下，**任意一組相互正交的斜軸全都是這個均勻正立方體的主軸**，轉動慣量始終是 $\frac{1}{6} M b^2\,\mathbf{1}$！

> 【課本補充】課本 §11.5 (p. 426) 稱三個主值全相等（$I_1 = I_2 = I_3$）的剛體為**球對稱陀螺（spherical top）**，故均勻正立方體在轉動動力學上與均勻實心球一樣同屬球對稱陀螺。

### 4.2 重要觀念修正：關鍵是「質量分布」而非「形狀」

[▶ 34:25](https://youtu.be/oRrIL4P4lFI?t=2065)

老師主動檢討自己稍早說的「若剛體**形狀**具有高度對稱性，便可直觀猜出主軸」其實有語病：

- 轉動慣量 $I_{ij}$ 取決於質量密度 $\rho\left(\vec r\right)$ 的積分，因此真正的關鍵是**質量分布具有高度對稱性**！
- 若一塊正立方體一半密度極大、一半密度極小，光有正立方體的外形並不會讓對稱軸成為主軸。
- 只有在**質量均勻分布**（$\rho = \text{常數}$）的特例下，「質量分布的對稱性」才退化為「幾何形狀的對稱性」。

---

## 5. 平行軸定理

[▶ 37:34](https://youtu.be/oRrIL4P4lFI?t=2254)

**平行軸定理（parallel-axis theorem / Steiner's theorem）**處理的是**純平移**（無旋轉，用不到正交矩陣 $\lambda$）的兩組體座標系之間轉動慣量分量的關係（課本 §11.6, Fig. 11-6, Eqs. (11.43)–(11.49), pp. 428–430）：

- 設有兩組對應軸互相平行的體座標系：
  - $x_1, x_2, x_3$ 座標系：原點在 $O$，粒子 $\alpha$ 位置向量為 $\vec r_\alpha = \left(x_{\alpha 1}, x_{\alpha 2}, x_{\alpha 3}\right)$，轉動慣量記為 $I_{ij}$；
  - $X_1, X_2, X_3$ 座標系：原點在 $Q$，粒子 $\alpha$ 位置向量為 $\vec R_\alpha = \left(X_{\alpha 1}, X_{\alpha 2}, X_{\alpha 3}\right)$，轉動慣量記為 $J_{ij}$。
- 定義由 $Q$ 指向 $O$ 的常向量 $\vec a = \left(a_1, a_2, a_3\right)$，則兩組座標關係為：

  $$
  \vec R_\alpha = \vec r_\alpha + \vec a \quad\Longleftrightarrow\quad X_{\alpha i} = x_{\alpha i} + a_i \qquad \left(i = 1, 2, 3\right)
  $$

將 $X_{\alpha i} = x_{\alpha i} + a_i$ 直接代入 $J_{ij} = \sum_\alpha m_\alpha\left(\delta_{ij}\sum_k X_{\alpha k}^2 - X_{\alpha i} X_{\alpha j}\right)$ 展開，即可得一般關係。

### 最實用的特例：$x$ 座標系原點 $O$ 選在剛體質心

[▶ 50:46](https://youtu.be/oRrIL4P4lFI?t=3046)

當 $O$ 點恰好是剛體的**質心**時，由質心定義：

$$
\sum_\alpha m_\alpha \vec r_\alpha = \vec 0 \quad\Longleftrightarrow\quad \sum_\alpha m_\alpha x_{\alpha i} = 0 \qquad \left(i = 1, 2, 3\right)
$$

所有交叉項全部消去！老師特別將相對於質心的轉動慣量加上下標 $CM$ 記為 $\left(I_{CM}\right)_{ij}$ 以免混淆，得到**平行軸定理**（課本 Eq. (11.48), p. 430）：

$$
\boxed{J_{ij} = \left(I_{CM}\right)_{ij} + M\left(\delta_{ij}\left\lvert\vec a\right\rvert^2 - a_i a_j\right)}
$$

> **課後驗算練習** [▶ 54:05](https://youtu.be/oRrIL4P4lFI?t=3245)：將例題二（$O = CM$，$\left(I_{CM}\right)_{ij} = \frac{1}{6}Mb^2\delta_{ij}$）與位移向量 $\vec a = \left(\frac{b}{2}, \frac{b}{2}, \frac{b}{2}\right)$ 代入上式，驗算是否正好得到例題一（頂角原點 $Q$）的 $J_{ii} = \frac{2}{3}Mb^2$ 與 $J_{ij} = -\frac{1}{4}Mb^2$（$i\neq j$）！

> 【課本補充】這正是課本 Example 11.6 (pp. 431–432) 的計算（課本反向由頂角 $J_{ij}$ 減去 $M\left(a^2\delta_{ij} - a_i a_j\right)$ 求出質心的 $I_{ij}$，Eq. (11.49)）。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 頂角正立方體主值 | $\lambda_1 = \frac{1}{6}Mb^2$，$\lambda_2 = \lambda_3 = \frac{11}{12}Mb^2$ | 第 3 列減第 2 列提出 $\left(\lambda - \frac{11}{12}\right)$ 避免硬展開 |
| 頂角正立方體主軸 | $\hat n_1 = \frac{1}{\sqrt{3}}\left(1,1,1\right)$；二重根平面 $a+b+c=0$ | 二重根僅 1 條獨立方程 $\Rightarrow 3-1=2$ 自由度，可取 $\left(1,-1,0\right)$ 與 $\left(1,1,-2\right)$ |
| 轉動慣量五性質 | 實數、異根正交、基底完備、半正定、三角不等式 | 前三項來自實對稱（Hermitian）；後兩項來自 $I_i = \sum m_\alpha\left(x_{\alpha j}^2 + x_{\alpha k}^2\right)$ |
| 質心正立方體 | $I = \frac{1}{6}Mb^2\mathbf{1} \Rightarrow I' = \lambda^T I \lambda = \frac{1}{6}Mb^2\mathbf{1}$ | 三重根；任何過質心的正交三軸皆為主軸（球對稱陀螺） |
| 對稱性前提 | 關鍵是**質量分布**的對稱性 | 僅當密度均勻（$\rho = \text{常數}$）時才退化為幾何形狀對稱 |
| 平行軸定理 | $J_{ij} = \left(I_{CM}\right)_{ij} + M\left(\delta_{ij}\lvert\vec a\rvert^2 - a_i a_j\right)$ | $O$ 在質心 $\Rightarrow \sum_\alpha m_\alpha x_{\alpha i} = 0$ 消去交叉項 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 主值、主軸與平行軸定理（轉動慣量單元完結） | 第 90–92 集：進入剛體運動學最後一個工具——**三個 Euler 角** |
| 球對稱陀螺與對稱陀螺（$I_1 = I_2 \neq I_3$） | 第 94–97 集：自由剛體穩定性與軸對稱剛體（陀螺）動力學 |

---

## 附：本集一句話總結

> **實戰求主值時善用列運算簡化行列式，重根對應多維正交子空間（三重根時任何軸都是主軸）；而座標軸僅做純平移時，由質心出發的平行軸定理 $J_{ij} = \left(I_{CM}\right)_{ij} + M\left(\delta_{ij}\lvert\vec a\rvert^2 - a_i a_j\right)$ 即可直接換算。**

---

*筆記依據林立教授「理論力學（二）」14-1 錄影逐字稿（whisper large-v3-turbo，55:48）、黑板影格與 `Thornton & Marion`（5th ed.）§§11.5–11.7 整理。*

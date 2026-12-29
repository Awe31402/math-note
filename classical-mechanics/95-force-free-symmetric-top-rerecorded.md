---
course: 理論力學（二）（中興大學物理系，林立）
episode: 95
lecture: 15-3（軸對稱自由剛體之運動，新錄製）
date: —
video: https://youtu.be/lx43gE0B6Eo
notes: 課本 `Thornton & Marion` Ch. 11 §11.10, Eqs. (11.131), (11.148), Figs. 11-12–11-13 (pp. 448–454)
---

# 第 95 集 · 15-3：軸對稱自由剛體之運動（新錄製） [▶ 影片](https://youtu.be/lx43gE0B6Eo)

← 上一集：[94](94-stability-of-free-rigid-body-rotation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[96](96-symmetric-top-with-external-torque.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 95 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:34，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.10, Eqs. (11.131), (11.148), Figs. 11-12–11-13, pp. 448–454
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／鋼鐵／鋼區」、「質心系」聽成「直行系／執行系／執行器」、「軸對稱」聽成「柔對稱／糾對稱／油對稱」、「球對稱」誤聽成軸對稱、「複數表示法」聽成「負數表示法／負數值表數法」、「瘦長／細長」聽成「受長」、「矮胖／短胖」聽成「i胖／段」、「守恆律」聽成「受盆率／手工定律／守宏率」、「標竿」聽成「標杆／標單」、「三重積」聽成「三重機」、「反時針」聽成「反式真」、「進動」聽成「靜動／進洞」、「穿刺」聽成「穿次」、「$\beta$」聽成「data」等。老師擦黑板與畫圖未發言時段字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集接續第 94 集例二（軸對稱自由剛體），完成兩個層次的幾何圖像：(1) 在**體座標系**中以複數表示法判斷 $\vec\omega$ 繞對稱軸 $x_3$ 進動的方向（細長型 $I > I_3$ 為順時針、短胖型 $I < I_3$ 為逆時針）；(2) 切回觀察者所在的**慣性系／質心系**，利用**五條守恆律**並嚴格證明 $\beta = \lvert\theta - \alpha\rvert$，給出比課本「雙圓錐純滾動」更直觀的**「旋轉門」與「俯視三點共線」圖像**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 體座標系中的進動方向：複數表示法](#1-體座標系中的進動方向複數表示法)
- [2. 切換到慣性系／質心系：五條守恆律](#2-切換到慣性系質心系五條守恆律)
- [3. 比較夾角大小：細長型與短胖型](#3-比較夾角大小細長型與短胖型)
- [4. 排除二選一：嚴格證明夾角關係](#4-排除二選一嚴格證明夾角關係)
- [5. 形象化圖像：課本雙圓錐 vs. 老師的旋轉門與俯視圖](#5-形象化圖像課本雙圓錐-vs-老師的旋轉門與俯視圖)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複數表示法 $z\left(t\right) = \omega_1 + i\omega_2$ 判斷體系內進動方向 | [▶ 00:00](https://youtu.be/lx43gE0B6Eo?t=0) | §11.10, Eq. (11.131), Fig. 11-12 (pp. 449–450) |
| 為何要切回慣性系／質心系；強調「質量分布」軸對稱 | [▶ 06:44](https://youtu.be/lx43gE0B6Eo?t=404) | §11.10 (p. 450) |
| 策略：逐一證明五條守恆律（含共平面三重積） | [▶ 09:50](https://youtu.be/lx43gE0B6Eo?t=590) | §11.10 (pp. 450–451) |
| 推導 $\tan\theta = \frac{I}{I_3}\tan\alpha$，區分 $I > I_3$ 與 $I < I_3$ | [▶ 21:18](https://youtu.be/lx43gE0B6Eo?t=1278) | §11.10 (p. 450) |
| 排除 $\beta = \theta + \alpha$，嚴格證明 $\beta = \lvert\theta - \alpha\rvert$ | [▶ 26:34](https://youtu.be/lx43gE0B6Eo?t=1594) | 老師獨家代數證明 |
| 課本「空間圓錐＋體圓錐純滾動」解說 | [▶ 43:14](https://youtu.be/lx43gE0B6Eo?t=2594) | Fig. 11-13 (p. 451，僅畫 $I_1 > I_3$) |
| 老師的「旋轉門」與「俯視三點共線」直觀解說 | [▶ 47:54](https://youtu.be/lx43gE0B6Eo?t=2874) | — |

> **符號沿用（同第 94 集）**：軸對稱剛體 $I_1 = I_2 \equiv I \neq I_3$，$x_3$ 為對稱軸（單位向量 $\hat e_3$）；$\omega_3 = \omega_{30} = \text{常數}$，且**本集一律取 $\omega_{30} > 0$**（$\omega_{30} < 0$ 留作簡單習題）；進動角頻率定義為 $\Omega \equiv \frac{I - I_3}{I}\omega_{30}$（與課本 Eq. (11.131) 差一負號）。

---

## 1. 體座標系中的進動方向：複數表示法

[▶ 00:00](https://youtu.be/lx43gE0B6Eo?t=0)

第 94 集已解出體座標系主軸分量：

$$
\omega_1\left(t\right) = A\cos\Omega t + B\sin\Omega t, \qquad \omega_2\left(t\right) = B\cos\Omega t - A\sin\Omega t, \qquad \omega_3\left(t\right) = \omega_{30}
$$

為了快速判別 $\vec\omega$ 在 $x_1$-$x_2$ 平面上的旋轉（進動）方向，仿照理論力學（一）引入複變數 $z\left(t\right) \equiv \omega_1\left(t\right) + i\,\omega_2\left(t\right)$（實部為 $\omega_1$、虛部為 $\omega_2$）：

$$
\begin{aligned}
z\left(t\right) &= \left(A\cos\Omega t + B\sin\Omega t\right) + i\left(B\cos\Omega t - A\sin\Omega t\right) \\
&= \left(A + iB\right)\left(\cos\Omega t - i\sin\Omega t\right) \\
&= \left(A + iB\right)e^{-i\Omega t} = z\left(0\right)e^{-i\Omega t}
\end{aligned}
$$

（代 $t = 0$ 即見 $A + iB = z\left(0\right)$；老師於 [▶ 02:38](https://youtu.be/lx43gE0B6Eo?t=158) 補回定義式漏寫的因子 $\omega_{30}$：$\Omega \equiv \frac{I - I_3}{I}\omega_{30}$。）

取 $\omega_{30} > 0$（並假設密度均勻以形狀比喻質量分布）：

| 情況 | 質量分布形狀（均勻時） | $\Omega = \frac{I - I_3}{I}\omega_{30}$ 符號 | $z\left(t\right)$ 相位因子 | 從 $+x_3$ 俯視 $x_1$-$x_2$ 平面之進動方向 |
|---|---|---|---|---|
| **$I > I_3$** | **細長型（長橄欖球／鉛筆）** | $\Omega > 0$ | $z\left(0\right)e^{-i\Omega t}$ | **順時針**（輻角隨時間減小） |
| **$I < I_3$** | **短胖型（扁圓盤／地球）** | $\Omega < 0$ | $z\left(0\right)e^{+i\lvert\Omega\rvert t}$ | **逆時針**（輻角隨時間增加） |

---

## 2. 切換到慣性系／質心系：五條守恆律

[▶ 06:44](https://youtu.be/lx43gE0B6Eo?t=404)

上面的進動是在**體座標系**裡看到的；但真實觀察者站在**慣性系（或過濾掉質心平移的質心系）**裡，對稱軸 $\hat e_3$ 自己也在動！老師再次提醒：「軸對稱」本質上是**質量空間分布的軸對稱**，僅在密度均勻時等同於幾何形狀對稱。

**分析策略**：充分利用**守恆律**施加越來越強的限制，把不可能的運動型態一一排除！

### 五條守恆律逐一證明

[▶ 09:50](https://youtu.be/lx43gE0B6Eo?t=590)

1. **守恆律 1：內角動量 $\vec L_{\text{內}}$ 恆定（大小與方向皆不變）**
   - 質心系中 $\left(\frac{d\vec L_{\text{內}}}{dt}\right)_{CM} = \vec\tau_{\text{外}}$ 永遠成立；自由剛體不受外力矩（$\vec\tau_{\text{外}} = \vec 0$），故 $\vec L_{\text{內}} = \text{常向量}$。
   - **$\vec L_{\text{內}}$ 的方向在空間中固定不動，可以當作「標竿」**！

2. **守恆律 2：$\vec\omega$ 與對稱軸 $\hat e_3$ 的夾角 $\alpha$ 恆定**
   - 因 $\lvert\vec\omega\rvert = \text{常數}$、$\omega_3 = \omega_{30} = \text{常數}$，垂直分量 $\sqrt{\omega_1^2 + \omega_2^2} = \text{常數}$，故

     $$
     \tan\alpha = \frac{\sqrt{\omega_1^2 + \omega_2^2}}{\omega_3} = \text{常數} \implies \alpha = \text{常數}
     $$

   - （註：黑板於 10:00 右側初寫時曾將分子分母顛倒寫成 $\frac{\omega_3}{\sqrt{\omega_1^2+\omega_2^2}}$，後段 34:00 推導時皆已寫成正確的 $\frac{\sqrt{\omega_1^2+\omega_2^2}}{\omega_3}$。）

3. **守恆律 3：$\vec L_{\text{內}}$ 與 $\vec\omega$ 的夾角 $\beta$ 恆定** [▶ 13:21](https://youtu.be/lx43gE0B6Eo?t=801)
   - 自由剛體內動能守恆（詳見老師理論力學（一）教學影片 5-2，亦於第 96 集 §1 補講受外力但無外力矩之情形）：

     $$
     KE_{\text{內}} = \frac{1}{2}\,\vec\omega\cdot\vec L_{\text{內}} = \frac{1}{2}\left\lvert\vec\omega\right\rvert\left\lvert\vec L_{\text{內}}\right\rvert\cos\beta = \text{常數}
     $$

   - 因為 $\lvert\vec\omega\rvert$ 與 $\lvert\vec L_{\text{內}}\rvert$ 皆為常數，故 $\cos\beta = \text{常數} \implies \beta = \text{常數}$。

4. **守恆律 4（最強限制）：$\vec L_{\text{內}}$、$\vec\omega$、$\hat e_3$ 時時刻刻共平面！** [▶ 14:58](https://youtu.be/lx43gE0B6Eo?t=898)
   - 三向量共平面的充要條件是純量三重積為零；純量三重積不依賴座標系，選最方便的**體座標系主軸**展開（善用 $I_1 = I_2 = I$）：

     $$
     \left(\vec L_{\text{內}}\times\vec\omega\right)\cdot\hat e_3 = \begin{vmatrix}I\omega_1 & I\omega_2 & I_3\omega_3 \\ \omega_1 & \omega_2 & \omega_3 \\ 0 & 0 & 1\end{vmatrix} = I\omega_1\omega_2 - I\omega_2\omega_1 = 0
     $$

   - **關鍵體會** [▶ 17:07](https://youtu.be/lx43gE0B6Eo?t=1027)：如果剛體不具軸對稱（$I_1 \neq I_2$），上式等於 $\left(I_1 - I_2\right)\omega_1\omega_2 \neq 0$，第 4 條守恆律立刻瓦解！這說明為何非對稱剛體（更遑論非剛體、受潮汐與大氣影響的地球自轉）運動極為複雜。

5. **守恆律 5：$\vec L_{\text{內}}$ 與對稱軸 $\hat e_3$ 的夾角 $\theta$ 恆定** [▶ 19:11](https://youtu.be/lx43gE0B6Eo?t=1151)
   - 既已知道三向量時時刻刻共平面，且其中兩對夾角（$\alpha$ 與 $\beta$）恆定，第三對夾角 $\theta$ 自然也恆定！

---

## 3. 比較夾角大小：細長型與短胖型

[▶ 21:18](https://youtu.be/lx43gE0B6Eo?t=1278)

在體座標系主軸下，利用 $I_1 = I_2 = I$ 直接比較 $\tan\theta$ 與 $\tan\alpha$：

$$
\tan\theta = \frac{\sqrt{L_1^2 + L_2^2}}{L_3} = \frac{\sqrt{I^2\omega_1^2 + I^2\omega_2^2}}{I_3\omega_3} = \frac{I}{I_3}\frac{\sqrt{\omega_1^2 + \omega_2^2}}{\omega_3} = \frac{I}{I_3}\tan\alpha
$$

$$
\boxed{\tan\theta = \frac{I}{I_3}\tan\alpha}
$$

（注意此處再度依賴 $I_1 = I_2 = I$。）由此立刻分出兩種幾何排列：
- **細長型（$I > I_3$）**：$\frac{I}{I_3} > 1 \implies \tan\theta > \tan\alpha \implies \mathbf{\theta > \alpha}$。
- **短胖型（$I < I_3$）**：$\frac{I}{I_3} < 1 \implies \tan\theta < \tan\alpha \implies \mathbf{\theta < \alpha}$。

---

## 4. 排除二選一：嚴格證明夾角關係

[▶ 26:34](https://youtu.be/lx43gE0B6Eo?t=1594)

老師指出一個容易忽略的漏洞：單靠五條守恆律與 $\theta > \alpha$（以 $I > I_3$ 為例），在共平面內仍有**兩種可能**的排列（$\vec\omega$ 與 $\vec L_{\text{內}}$ 在 $\hat e_3$ 同側或異側）：
- 排列 A：$\vec\omega$ 夾在 $\vec L_{\text{內}}$ 與 $\hat e_3$ 之間 $\implies \beta = \theta - \alpha$；
- 排列 B：$\hat e_3$ 夾在 $\vec L_{\text{內}}$ 與 $\vec\omega$ 之間 $\implies \beta = \theta + \alpha$。

（對 $I < I_3$ 同樣面臨 $\beta = \alpha - \theta$ vs. $\beta = \theta + \alpha$ 的二選一。）

### 代數證明：$\beta$ 必等於 $\lvert\theta - \alpha\rvert$

[▶ 32:46](https://youtu.be/lx43gE0B6Eo?t=1966)

從內動能的兩種寫法出發：

$$
\frac{1}{2}\left\lvert\vec\omega\right\rvert\left\lvert\vec L_{\text{內}}\right\rvert\cos\beta = \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega = \frac{1}{2}\left[I\left(\omega_1^2 + \omega_2^2\right) + I_3\omega_3^2\right]
$$

故

$$
\cos\beta = \frac{I\left(\omega_1^2 + \omega_2^2\right) + I_3\omega_3^2}{\sqrt{\omega_1^2 + \omega_2^2 + \omega_3^2}\sqrt{L_1^2 + L_2^2 + L_3^2}}
$$

利用 $\omega_1^2 + \omega_2^2 = \omega_3^2\tan^2\alpha$ 與 $L_1^2 + L_2^2 = L_3^2\tan^2\theta$，配合 $1 + \tan^2\alpha = \sec^2\alpha$ 與 $L_3 = I_3\omega_3$ 化簡：

- 分母兩根號化為 $\left(\omega_3\sec\alpha\right)\left(L_3\sec\theta\right) = \frac{I_3\omega_3^2}{\cos\alpha\cos\theta}$；
- 分子化為 $\left(I\tan^2\alpha + I_3\right)\omega_3^2$。

消去 $\omega_3^2$，得關鍵恆等式：

$$
\cos\beta = \frac{I\tan^2\alpha + I_3}{I_3}\cos\alpha\cos\theta = \cos\alpha\cos\theta + \frac{I}{I_3}\tan^2\alpha\cos\alpha\cos\theta
$$

（由 $\frac{I\tan^2\alpha + I_3}{I_3} > 1$ 已立刻看出 $\cos\beta > \cos\alpha\cos\theta$，足以排除 $\beta = \theta + \alpha$；更進一步，老師將證明第二項等於 $\sin\theta\sin\alpha$ 留作簡單習題 [▶ 39:35](https://youtu.be/lx43gE0B6Eo?t=2375)。）

> 以下**不是逐字稿內容**，是依第 3 節 $\tan\theta = \frac{I}{I_3}\tan\alpha$ 推論的習題解答：
> $$
> \frac{I}{I_3}\tan^2\alpha\cos\alpha\cos\theta = \left(\frac{I}{I_3}\tan\alpha\right)\left(\tan\alpha\cos\alpha\right)\cos\theta = \left(\tan\theta\right)\left(\sin\alpha\right)\cos\theta = \sin\theta\sin\alpha
> $$
> 代回即得 $\cos\beta = \cos\alpha\cos\theta + \sin\alpha\sin\theta = \cos\left(\theta - \alpha\right)$，因此：
> - 當 $I > I_3$（$\theta > \alpha$）：$\boxed{\beta = \theta - \alpha}$（$\vec\omega$ 夾在 $\vec L_{\text{內}}$ 與 $\hat e_3$ 之間）；
> - 當 $I < I_3$（$\theta < \alpha$）：$\boxed{\beta = \alpha - \theta}$（$\vec L_{\text{內}}$ 夾在 $\vec\omega$ 與 $\hat e_3$ 之間）。

---

## 5. 形象化圖像：課本雙圓錐 vs. 老師的旋轉門與俯視圖

[▶ 43:14](https://youtu.be/lx43gE0B6Eo?t=2594)

所有不確定性全數排除，現在只剩下唯一確定的空間運動！

### 5.1 課本的「雙圓錐純滾動」圖像（Fig. 11-13, p. 451）

- **空間圓錐（space cone）**：以固定不動的標竿 $\vec L_{\text{內}}$ 為對稱軸、半頂角為 $\beta$ 的固定圓錐。
- **體圓錐（body cone）**：以剛體對稱軸 $\hat e_3$ 為對稱軸、半頂角為 $\alpha$ 的可動圓錐。
- 兩圓錐相切於瞬時轉軸 $\vec\omega$，體圓錐繞著固定不動的空間圓錐做**純滾動**：
  - **$I > I_3$（細長型，$\beta = \theta - \alpha$）**：體圓錐在空間圓錐**外側**純滾動（課本 Fig. 11-13, p. 451）。
  - **$I < I_3$（短胖型，$\beta = \alpha - \theta$）**：【口頭】課堂口頭以同樣的雙圓錐類比說明（課本 pp. 450–451 未畫此圖）——體圓錐較大，把空間圓錐**包在裡面**沿內壁純滾動。

### 5.2 老師的「旋轉門」與「俯視三點共線」圖像

[▶ 47:54](https://youtu.be/lx43gE0B6Eo?t=2874)

【口頭】老師認為課本雙圓錐固然正確，但過於囉嗦；既然已證出五條守恆律與 $\beta = \lvert\theta - \alpha\rvert$，直接想像一張**虛擬的剛性平面（白紙）**，把標竿 $\vec L_{\text{內}}$、瞬時角速度 $\vec\omega$ 與對稱軸 $\hat e_3$ 全部「凍結」在這個平面上（三者相對夾角全固定）：

- **旋轉門圖像**：以不動的 $\vec L_{\text{內}}$ 為門軸，整張平面像**旋轉門**一樣繞著 $\vec L_{\text{內}}$ 勻速旋轉！
- **老師課堂上給出的俯視圖方向**（以垂直 $\vec L_{\text{內}}$ 的水平截面截之，三射線穿刺出三個點）：
  - **細長型 $I > I_3$（$\omega_{30} > 0$）**：$\vec L_{\text{內}}$ 點不動，三點依序為 $\vec L_{\text{內}} - \vec\omega - \hat e_3$ 共線；老師把第 1 節的順時針直接畫到旋轉門上，說成繞 $\vec L_{\text{內}}$ **順時針**旋轉。
  - **短胖型 $I < I_3$（$\omega_{30} > 0$）**：$\vec L_{\text{內}}$ 點不動且位居中間，三點依序為 $\vec\omega - \vec L_{\text{內}} - \hat e_3$ 共線；老師說成繞 $\vec L_{\text{內}}$ **逆時針**旋轉。

> 以下**不是逐字稿內容**，是依課本 Eq. (11.148) (p. 454) 推論的（**旋轉門在慣性系中的實際旋轉方向更正**）：
>
> 第 1 節證出的「$I > I_3$ 順時針、$I < I_3$ 逆時針」是在**體座標系**裡看到的 $\vec\omega$ 繞對稱軸 $x_3$ 的進動方向（該結論本身正確）。但旋轉門是在**慣性系／質心系**中觀察對稱軸繞固定標竿 $\vec L_{\text{內}}$ 的進動，其進動角速度為（課本 Eq. (11.148), p. 454）：
> $$
> \dot\phi = \frac{\left\lvert\vec L_{\text{內}}\right\rvert}{I} > 0
> $$
> 因為 $\left\lvert\vec L_{\text{內}}\right\rvert > 0$ 且 $I > 0$，當 $\omega_{30} > 0$ 時，從 $\vec L_{\text{內}}$ 箭頭端往下俯瞰，**不論 $I > I_3$ 還是 $I < I_3$，旋轉門在慣性系裡都是逆時針旋轉**（與數值積分驗算一致，例如 $I = 2, I_3 = 1$ 與 $I = 1, I_3 = 1.8$ 皆得 $\dot\phi = \lvert\vec L_{\text{內}}\rvert / I > 0$；兩個參考系看到的轉向可以不同，是因為剛體本身也在自轉）。詳見[第 96 集 §1](96-symmetric-top-with-external-torque.md#1-補講例二為什麼夾角都固定)。

> （註：第 96 集 §1 開頭老師另外補講了「受外力但相對於質心外力矩為零時，內動能為何仍守恆」的細節，並再次回顧此旋轉門圖像。）

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 體系內進動方向 | $z\left(t\right) = \omega_1 + i\omega_2 = z\left(0\right)e^{-i\Omega t}$ | $\Omega = \frac{I - I_3}{I}\omega_{30}$；$\omega_{30} > 0$ 時 $I > I_3$ 順時針、$I < I_3$ 逆時針 |
| 五條守恆律 | $\vec L_{\text{內}}$ 恆定、$\alpha$ 恆定、$\beta$ 恆定、三者共面、$\theta$ 恆定 | $\left(\vec L_{\text{內}}\times\vec\omega\right)\cdot\hat e_3 = \left(I - I\right)\omega_1\omega_2 = 0$，高度依賴軸對稱 |
| 夾角比值 | $\tan\theta = \frac{I}{I_3}\tan\alpha$ | $I > I_3 \Rightarrow \theta > \alpha$；$I < I_3 \Rightarrow \theta < \alpha$ |
| 夾角加減關係 | $\cos\beta = \cos\left(\theta - \alpha\right) \Rightarrow \beta = \lvert\theta - \alpha\rvert$ | 由 $KE_{\text{內}} = \frac{1}{2}\vec\omega\cdot\vec L_{\text{內}}$ 排除 $\beta = \theta + \alpha$ |
| 空間運動圖像 | 體圓錐繞空間圓錐純滾動 $\equiv$ 共面「旋轉門」繞 $\vec L_{\text{內}}$ 轉 | $I > I_3$：$\vec\omega$ 在中間（外滾）；$I < I_3$：$\vec L_{\text{內}}$ 在中間（內包滾）；慣性系下進動角速度 $\dot\phi = \lvert\vec L_{\text{內}}\rvert / I > 0$（兩種皆逆時針） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 內動能守恆與旋轉門圖像 | 第 96 集 §1：補講受外力但無外力矩時內動能仍守恆的條件 |
| 軸對稱剛體加上重力外力矩 | 第 96–97 集：例三——底端固定於地面的軸對稱重陀螺運動 |

---

## 附：本集一句話總結

> **在慣性系看軸對稱自由剛體：$\vec L_{\text{內}}$（不動標竿）、$\vec\omega$ 與對稱軸 $\hat e_3$ 時時刻刻共平面且夾角固定（$\beta = \lvert\theta - \alpha\rvert$），三者就像被凍結在同一扇「旋轉門」上繞著 $\vec L_{\text{內}}$ 穩定旋轉。**

---

*筆記依據林立教授「理論力學（二）」15-3 錄影逐字稿（whisper large-v3-turbo，55:34）、黑板影格與 `Thornton & Marion`（5th ed.）§11.10 整理。*

---
course: 理論力學（二）（中興大學物理系，林立）
episode: 97
lecture: 16-2（受外力矩的軸對稱剛體之運動，續）
date: —
video: https://youtu.be/vE1SF09zd_M
notes: 課本 `Thornton & Marion` Ch. 11 §11.11, Eqs. (11.163)–(11.174), Figs. 11-16–11-17 (pp. 457–460)
---

# 第 97 集 · 16-2：受外力矩的軸對稱剛體之運動（續） [▶ 影片](https://youtu.be/vE1SF09zd_M)

← 上一集：[96](96-symmetric-top-with-external-torque.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[98](98-small-oscillations.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 97 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（58:02，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.11, Eqs. (11.163)–(11.174), Figs. 11-16–11-17, pp. 457–460
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／鋼琴」、「守恆量」聽成「手同量／首篷量／受棱量」、「$\mathcal{E}$」聽成「Y／Epsilon」、「$P_\phi$ 與 $P_\psi$」聽成「PV／PVC／P普C／PC」、「$\dot\phi$」聽成「P dot / C dot / Feedout / 非道」、「進動」聽成「靜動／進洞／進中」、「搖晃進動」聽成「搖晃進洞／搖擺進動」、「共軛動量」聽成「共惡動量／供額動量」、「轉動慣量主值譜」聽成「主軸譜／組織譜」、「Kronecker delta」聽成「Chronica ΔIJ」、「$\varepsilon_{ijk}$」聽成「YIJK」、「反時針」聽成「反視針」等。老師板書與畫圖未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集接續第 96 集的有效位能 $U_{\text{eff}}\left(\theta\right)$，對受重力力矩的軸對稱重陀螺做完整的定性與半定量分析：(1) **穩定進動（$\mathcal{E} = U_{\text{eff, min}}$）**：推出自轉角速率下限 $\omega_{30} \ge \frac{2}{I_3}\sqrt{MghI\cos\theta_0}$（$0 < \theta_0 < \frac{\pi}{2}$ 時有快慢兩支同向進動；$\frac{\pi}{2} < \theta_0 < \pi$ 時無下限且一正一負）；(2) **搖晃進動／章動（$\mathcal{E} > U_{\text{eff, min}}$）**：在虛擬球面上畫出 $\dot\phi$ 不變號與會變號（打結）的軌跡並留下思考題；(3) 總結整個剛體運動單元的核心特色（**主值譜唯一決定轉動模式**）並佈置兩道思考習題。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 有效位能曲線與兩種運動型態](#1-有效位能曲線與兩種運動型態)
- [2. 穩定進動：轉速下限與快慢進動](#2-穩定進動轉速下限與快慢進動)
- [3. 搖晃進動（章動）與虛擬球面軌跡](#3-搖晃進動章動與虛擬球面軌跡)
- [4. 剛體運動全單元總結：主值譜決定轉動模式](#4-剛體運動全單元總結主值譜決定轉動模式)
- [5. 課後兩道進階習題](#5-課後兩道進階習題)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與其他集數的連結](#7-與其他集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 畫出 $U_{\text{eff}}\left(\theta\right)$ 曲線，區分 $\mathcal{E}_2$（穩定）與 $\mathcal{E}_1$（搖晃） | [▶ 00:00](https://youtu.be/vE1SF09zd_M?t=0) | Eq. (11.163), Fig. 11-16 (p. 457) |
| 穩定進動：$\left.\frac{\partial U_{\text{eff}}}{\partial\theta}\right\rvert_{\theta_0} = 0$ 與 $\beta$ 的二次方程 | [▶ 09:59](https://youtu.be/vE1SF09zd_M?t=599) | Eqs. (11.165)–(11.168) (p. 458) |
| 實數解條件：推出自轉角速率下限 $\omega_{30} \ge \frac{2}{I_3}\sqrt{MghI\cos\theta_0}$ | [▶ 16:19](https://youtu.be/vE1SF09zd_M?t=979) | Eqs. (11.169)–(11.171) (p. 458) |
| 細分 $0 < \theta_0 < \frac{\pi}{2}$ 與 $\frac{\pi}{2} < \theta_0 < \pi$ 的快慢進動 | [▶ 24:37](https://youtu.be/vE1SF09zd_M?t=1477) | §11.11 (pp. 458–459) |
| 搖晃進動（章動）：$\dot\phi$ 不變號 vs. 會變號的虛擬球面軌跡與思考題 | [▶ 35:47](https://youtu.be/vE1SF09zd_M?t=2147) | Fig. 11-17, Eqs. (11.173)–(11.174) (pp. 459–460) |
| 總結剛體動力學複雜原因與「主值譜決定運動模式」 | [▶ 47:26](https://youtu.be/vE1SF09zd_M?t=2846) | 老師獨家統整 |
| 佈置兩道課後習題（主值譜不變性；$\delta_{ij}, \varepsilon_{ijk}, \varepsilon_{i_1\cdots i_N}$ 張量性） | [▶ 55:39](https://youtu.be/vE1SF09zd_M?t=3339) | Ch. 11 延伸習題 |

---

## 1. 有效位能曲線與兩種運動型態

[▶ 00:00](https://youtu.be/vE1SF09zd_M?t=0)

接續第 96 集的能量守恆式（課本 Eq. (11.163), p. 457）：

$$
\frac{1}{2}I\dot\theta^2 + U_{\text{eff}}\left(\theta\right) = \mathcal{E}, \qquad U_{\text{eff}}\left(\theta\right) = Mgh\cos\theta + \frac{\left(P_\phi - P_\psi\cos\theta\right)^2}{2I\sin^2\theta}
$$

在 $\theta \in \left(0, \pi\right)$ 區間定性繪製 $U_{\text{eff}}\left(\theta\right)$ 曲線：
- 第一項 $Mgh\cos\theta$ 隨 $\theta$ 由 $+Mgh$ 單調遞減至 $-Mgh$。
- 第二項（假設初始條件不巧合滿足 $P_\phi = \pm P_\psi$）：分子在兩端點（$\theta \to 0^+$ 與 $\theta \to \pi^-$）不趨近於 $0$，而分母 $2I\sin^2\theta \to 0^+$，因此第二項在兩端皆發散至 $+\infty$。
- 兩項相加後的總有效位能 $U_{\text{eff}}\left(\theta\right)$ 呈現兩端發散、中間有一**極小值** $U_{\text{eff, min}}$（位於 $\theta = \theta_0$）的 U 型曲線（課本 Fig. 11-16, p. 457）。

守恆常數 $\mathcal{E}$ 由初始條件決定，據此分出兩種基本運動型態：

| 能量條件 | 傾斜角 $\theta\left(t\right)$ 行為 | 運動名稱 |
|---|---|---|
| **$\mathcal{E} = \mathcal{E}_2 = U_{\text{eff, min}}$** | 恆固定在單一角度 $\theta\left(t\right) = \theta_0$ | **穩定進動（steady precession）** |
| **$\mathcal{E} = \mathcal{E}_1 > U_{\text{eff, min}}$** | 在兩轉折點之間來回擺盪：$\theta_1 \le \theta\left(t\right) \le \theta_2$ | **搖晃進動／章動（nutation）** |

---

## 2. 穩定進動：轉速下限與快慢進動

[▶ 09:59](https://youtu.be/vE1SF09zd_M?t=599)

### 2.1 求極小值條件與 $\beta$ 的形式解

穩定進動發生在 $U_{\text{eff}}$ 的極小點 $\theta_0$，滿足 $\left.\frac{\partial U_{\text{eff}}}{\partial\theta}\right\rvert_{\theta = \theta_0} = 0$（課本 Eq. (11.165), p. 458）：

$$
-Mgh\sin\theta_0 + \frac{P_\psi\sin^2\theta_0\left(P_\phi - P_\psi\cos\theta_0\right) - \cos\theta_0\left(P_\phi - P_\psi\cos\theta_0\right)^2}{I\sin^3\theta_0} = 0
$$

定義輔助變數（課本 Eq. (11.166), p. 458）：

$$
\beta \equiv P_\phi - P_\psi\cos\theta_0
$$

同乘 $-I\sin^3\theta_0$ 整理成關於 $\beta$ 的一元二次方程（課本 Eq. (11.167), p. 458）：

$$
\left(\cos\theta_0\right)\beta^2 - \left(P_\psi\sin^2\theta_0\right)\beta + MghI\sin^4\theta_0 = 0
$$

套用求根公式得**形式解**（老師特別強調框住「解」字，因為 $\beta$ 本身含有未知的 $\theta_0$，並非真正解出 $\theta_0$；課本 Eq. (11.168), p. 458）[▶ 15:19](https://youtu.be/vE1SF09zd_M?t=919)：

$$
\boxed{\beta = \frac{P_\psi\sin^2\theta_0}{2\cos\theta_0}\left(1 \pm \sqrt{1 - \frac{4MghI\cos\theta_0}{P_\psi^2}}\right)}
$$

### 2.2 自轉角速率下限（$0 < \theta_0 < \frac{\pi}{2}$）

[▶ 16:19](https://youtu.be/vE1SF09zd_M?t=979)

由於 $P_\phi, P_\psi, \cos\theta_0$ 全為實數，$\beta$ **必為實數**，因此根號內判別式不可為負：

$$
1 - \frac{4MghI\cos\theta_0}{P_\psi^2} \ge 0 \implies P_\psi^2 \ge 4MghI\cos\theta_0
$$

又 $P_\psi$ 為對稱軸角動量，即 $P_\psi = I_3\omega_{30}$（守恆常數），代入得（課本 Eqs. (11.169)–(11.170), p. 458）：

$$
\boxed{\omega_{30} \ge \frac{2}{I_3}\sqrt{MghI\cos\theta_0} \qquad \left(0 < \theta_0 < \frac{\pi}{2}\right)}
$$

**物理結論**：當陀螺直立偏斜於水平面之上（$0 < \theta_0 < \frac{\pi}{2}$，$\cos\theta_0 > 0$）時，繞對稱軸的自轉角速率 $\omega_{30}$ 必須**夠大（超過此下限）**，才有可能維持穩定進動！

### 2.3 依傾斜角 $\theta_0$ 區分兩種穩定進動情況

[▶ 24:37](https://youtu.be/vE1SF09zd_M?t=1477)

由第 96 集知進動角速度 $\dot\phi = \frac{P_\phi - P_\psi\cos\theta}{I\sin^2\theta}$，在穩定進動（$\theta = \theta_0$）時為常數（課本 Eq. (11.171), p. 458）：

$$
\dot\phi_0 = \frac{\beta}{I\sin^2\theta_0}
$$

| 傾斜角範圍 | $\cos\theta_0$ 符號 | $\omega_{30}$ 是否有下限？ | $\beta$ 與 $\dot\phi_0$ 的兩個實數解 | 物理圖像（假設 $P_\psi > 0$） |
|---|---|---|---|---|
| **$0 < \theta_0 < \frac{\pi}{2}$**（重心在支點上方） | 正 | **有**：$\omega_{30} \ge \frac{2}{I_3}\sqrt{MghI\cos\theta_0}$ | 兩個**正實數解**（根號值 $< 1$） | 兩支同向（逆時針）穩定進動：**一快（$\dot\phi_{0(+)}$）、一慢（$\dot\phi_{0(-)}$）** |
| **$\frac{\pi}{2} < \theta_0 < \pi$**（懸吊在支點下方） | 負 | **無下限**（判別式恆 $> 1$） | **一正一負**兩實數解（根號值 $> 1$） | 課堂與課本 p. 459 說成「快正向、慢反向」；但依 Eq. (11.168) 精確符號應為**快的是反向（順時針）、慢的是正向（逆時針）**（詳見下方更正） |

> 以下**不是逐字稿內容**，是依 Eq. (11.168) 與 Eq. (11.172) 驗算推論的（**課堂與課本 p. 459 正負號更正**）：
>
> 當 $P_\psi > 0$ 且 $\frac{\pi}{2} < \theta_0 < \pi$（$\cos\theta_0 < 0$）時，Eq. (11.168) 分母 $2\cos\theta_0 < 0$，且根號值 $\sqrt{1 - \frac{4MghI\cos\theta_0}{P_\psi^2}} > 1$：
> - 取 $+$ 號：$\beta_+ = \frac{P_\psi\sin^2\theta_0}{2\cos\theta_0}\left(1 + \sqrt{\cdots}\right) < 0$，絕對值較大 $\implies$ **快進動是反向（順時針，$\dot\phi_{0(+)} < 0$）**；
> - 取 $-$ 號：$\beta_- = \frac{P_\psi\sin^2\theta_0}{2\cos\theta_0}\left(1 - \sqrt{\cdots}\right) > 0$，絕對值較小 $\implies$ **慢進動是正向（逆時針，$\dot\phi_{0(-)} > 0$）**。
>
> 這與高速極限 Eq. (11.172) 也完全一致：$\dot\phi_{0(+)} \cong \frac{I_3\omega_3}{I\cos\theta_0} < 0$、$\dot\phi_{0(-)} \cong \frac{Mgh}{I_3\omega_3} > 0$（例如取 $I = Mgh = 1$、$P_\psi = 10$、$\theta_0 = 120^\circ$，得 $\dot\phi_0 \approx -20.10$ 與 $+0.0995$）。課堂 [▶ 31:52](https://youtu.be/vE1SF09zd_M?t=1912) 與課本 p. 459 敘述將快慢與正反向配對寫反了。

> 【課本補充】在高速陀螺極限（$P_\psi$ 很大）下，課本 Eq. (11.172) (p. 459) 將根號泰勒展開，給出快慢進動的近似公式：$\dot\phi_{0(+)} \cong \frac{I_3\omega_3}{I\cos\theta_0}$（快進動）與 $\dot\phi_{0(-)} \cong \frac{Mgh}{I_3\omega_3}$（慢進動，即日常最常觀察到的陀螺進動）。

---

## 3. 搖晃進動（章動）與虛擬球面軌跡

[▶ 35:47](https://youtu.be/vE1SF09zd_M?t=2147)

當 $\mathcal{E} = \mathcal{E}_1 > U_{\text{eff, min}}$ 時，對稱軸傾斜角 $\theta\left(t\right)$ 在 $\theta_1$（最高點）與 $\theta_2$（最低點）之間來回振盪，同時對稱軸以角速度

$$
\dot\phi\left(t\right) = \frac{P_\phi - P_\psi\cos\theta\left(t\right)}{I\sin^2\theta\left(t\right)}
$$

繞鉛直軸 $x_3{}'$ 進動。因為分母恆大於 $0$，而分子隨 $\cos\theta \in \left[\cos\theta_2, \cos\theta_1\right]$ 變化，依初始常數 $P_\phi, P_\psi$ 的相對大小，分為兩類（採課本以支點 $O$ 為球心的**虛擬球面**，追蹤對稱軸 $x_3$ 穿刺球面的軌跡，對應 Fig. 11-17, p. 459）：

1. **$\dot\phi$ 不變號**（例如 $\lvert P_\phi\rvert > \lvert P_\psi\rvert$ 且 $\dot\phi > 0$）：軌跡在緯線圈 $\theta_1$ 與 $\theta_2$ 之間呈單調前進的波浪狀（課本 Fig. 11-17(a)）。
2. **$\dot\phi$ 會變號**（$\lvert P_\phi\rvert < \lvert P_\psi\rvert$ 且過零點落在 $\left(\theta_1, \theta_2\right)$ 內）：軌跡在前進與倒退之間切換，在虛擬球面上畫出一連串**打結的環圈（looping motion）**（課本 Fig. 11-17(b)）。

> 【課本補充】介於兩者之間的臨界情況是 $\dot\phi\rvert_{\theta = \theta_1} = 0$ 與 $\dot\theta\rvert_{\theta = \theta_1} = 0$（課本 Eqs. (11.173)–(11.174), Fig. 11-17(c), pp. 459–460），對應「讓陀螺自轉後從傾斜角 $\theta_1$ 靜止釋放」的常見實驗，軌跡在上方 $\theta_1$ 處形成尖點（cusplike motion）。

### 老師留下的思考問題：打結的環圈為什麼都在上方 $\theta_1$、不在下方 $\theta_2$？

[▶ 42:08](https://youtu.be/vE1SF09zd_M?t=2528)

老師在黑板並排畫了兩種打結曲線：左邊的環圈在**上方 $\theta_1$ 處**（往下滑後前進、往上抬時打小圈倒退），右邊則反過來把環圈畫在**下方 $\theta_2$ 處**，問同學：兩種情況都可能發生，還是只有左邊才可能？

> 以下**不是逐字稿內容**，是依能量守恆與 $\dot\phi$ 公式給出的定性說明：
>
> **只有環圈在上方 $\theta_1$ 處（課本 Fig. 11-17(b)）才可能發生。**
> 1. **切線速率大小不對稱**：由能量守恆 $\frac{1}{2}I\dot\theta^2 + \frac{1}{2}I\dot\phi^2\sin^2\theta + Mgh\cos\theta = \mathcal{E}$，在上下兩轉折點皆有 $\dot\theta = 0$，故水平切線速度平方 $v_\phi^2 \propto I\dot\phi^2\sin^2\theta = 2\left(\mathcal{E} - Mgh\cos\theta\right)$。
> 2. 因為 $\theta_1 < \theta_2 \implies \cos\theta_1 > \cos\theta_2$，下方 $\theta_2$ 的重力位能 $Mgh\cos\theta_2$ **較低**，故下方轉折點 $\theta_2$ 的水平切線速率 $\lvert\dot\phi\rvert\sin\theta$ 嚴格大於上方轉折點 $\theta_1$。
> 3. 定性而言，較快的一側（下方 $\theta_2$）主導整體淨進動方向，而較慢的短暫倒退（形成小環圈）則出現在較高的 $\theta_1$ 側（註：因角速度 $\dot\phi$ 尚須除以 $\sin\theta$，上述比較僅為定性說明；實際隨機抽檢 20000 組會變號的初始條件做數值積分，淨進動方向皆與下方 $\theta_2$ 相同，環圈皆位於上方 $\theta_1$）。

---

## 4. 剛體運動全單元總結：主值譜決定轉動模式

[▶ 47:26](https://youtu.be/vE1SF09zd_M?t=2846)

講完三個剛體動力學例題後，老師為整個第 11 章做深度總結：

1. **為何剛體動力學特別困難？**
   - 並非計算技巧難，而是**觀念上的注意事項極多**（參考點／基準點、哪個點有資格當原點、$\frac{d}{dt}$ 相對於哪個參考系、三層一致性等），稍一疏忽就全盤不自洽；
   - 一旦缺乏軸對稱（$I_1 \neq I_2$），連不受外力矩的自由剛體都不好解。
2. **剛體轉動最驚人的普適特色——「主值譜唯一決定轉動模式」** [▶ 51:02](https://youtu.be/vE1SF09zd_M?t=3062)：
   - 把體座標系選在主軸上，轉動慣量只剩三個數字——**主值譜（principal-moment spectrum）** $\left(I_1, I_2, I_3\right)$（須符合三角不等式，例如 $\left(2, 3, 4\right)$）。
   - **只要兩個剛體的主值譜完全相同，不管它們材質、外形、質量分布差異多大，它們的轉動運動模式完全一模一樣！**
   - 這也徹底解開第 89 集的不可思議現象：均勻正立方體與均勻正圓球體（只要 $I_1 = I_2 = I_3$ 相同）的轉動模式完全相同，儘管正立方體有稜有角！

---

## 5. 課後兩道進階習題

[▶ 55:39](https://youtu.be/vE1SF09zd_M?t=3339)

下課前老師在黑板上留給同學兩道延伸思考習題：

1. **主值譜在座標系轉動下的不變性**：
   - 課本有一道習題要證明 $\operatorname{tr} I = I_1 + I_2 + I_3$ 在座標軸轉動下不變；老師認為這還不夠強，要求同學進一步證明整個**本徵值譜（主值譜）$\left\{I_1, I_2, I_3\right\}$ 在座標系轉動下不變**（既然本徵值譜不變，其和 $\operatorname{tr} I$ 自然不變）。
2. **證明常見幾何符號的張量階數**：
   - 依座標轉動下的分量變換定義，證明在三維（乃至 $N$ 維）空間中：
     - Kronecker delta $\delta_{ij}$ 是**二階張量**；
     - Levi-Civita 符號 $\varepsilon_{ijk}$ 是**三階張量**（更精確為軸張量／贗張量，在純旋轉 $\det\lambda = +1$ 下滿足三階張量變換）；
     - 推廣至 $N$ 階行列式定義中的 $\varepsilon_{i_1 i_2 \cdots i_N}$ 是 **$N$ 階張量**（提示：熟練運用行列式的排列／置換 permutation 定義式即可證明）。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 有效位能 | $U_{\text{eff}}\left(\theta\right) = Mgh\cos\theta + \frac{\left(P_\phi - P_\psi\cos\theta\right)^2}{2I\sin^2\theta}$ | 當 $P_\phi \neq \pm P_\psi$ 時兩端 $\theta\to 0,\pi$ 發散至 $+\infty$ |
| 穩定進動方程 | $\left(\cos\theta_0\right)\beta^2 - \left(P_\psi\sin^2\theta_0\right)\beta + MghI\sin^4\theta_0 = 0$ | $\beta \equiv P_\phi - P_\psi\cos\theta_0$，由 $\left.\frac{\partial U_{\text{eff}}}{\partial\theta}\right\rvert_{\theta_0} = 0$ 導出 |
| 自轉角速率下限 | $\omega_{30} \ge \frac{2}{I_3}\sqrt{MghI\cos\theta_0}$（$0 < \theta_0 < \frac{\pi}{2}$） | $\beta$ 須為實數 $\Rightarrow$ 判別式 $\ge 0$；$\theta_0 > \frac{\pi}{2}$ 時無下限 |
| 快慢進動 | $\dot\phi_0 = \frac{\beta}{I\sin^2\theta_0}$ | $0 < \theta_0 < \frac{\pi}{2}$ 兩正解（同向一快一慢）；$\frac{\pi}{2} < \theta_0 < \pi$ 一正一負 |
| 搖晃進動（章動） | $\theta_1 \le \theta\left(t\right) \le \theta_2$，$\dot\phi = \frac{P_\phi - P_\psi\cos\theta}{I\sin^2\theta}$ | $\dot\phi$ 不變號 $\Rightarrow$ 波浪；變號 $\Rightarrow$ 上方 $\theta_1$ 打結環圈 |
| 剛體轉動普適性 | 主值譜 $\left(I_1, I_2, I_3\right)$ 唯一決定轉動模式 | 與材質、外型無關（均勻立方體與球體同模式） |

---

## 7. 與其他集數的連結

| 本集觀念 | 與其他集數的對應 |
|---|---|
| 有效位能 $U_{\text{eff}}\left(\theta\right)$ 的推導 | [第 96 集](96-symmetric-top-with-external-torque.md) §§4–8：由拉氏量與三個守恆量 $P_\phi, P_\psi, E$ 導出 |
| 均勻立方體與球體轉動模式相同 | [第 89 集](89-solving-principal-moments-and-axes.md) §4：質心原點下 $I = \frac{1}{6}Mb^2\mathbf{1}$ 在任意旋轉下不變 |
| 張量轉動變換定義（課後習題二） | [第 88 集](88-principal-moments-and-principal-axes-continued.md) §2：純量、向量、各階張量的嚴格定義 |
| 第 11 章剛體動力學完結 | [第 98 集](98-small-oscillations.md)：學期最後一堂，進入第 12 章「小振幅振盪」 |

---

## 附：本集一句話總結

> **重陀螺要在傾斜角 $\theta_0 < 90^\circ$ 下穩定進動，自轉速率必須高於下限 $\frac{2}{I_3}\sqrt{MghI\cos\theta_0}$；能量再高一點就在 $\theta_1, \theta_2$ 間搖晃章動——而一切剛體的轉動模式，歸根結柢全由三個主值 $\left(I_1, I_2, I_3\right)$ 唯一決定。**

---

*筆記依據林立教授「理論力學（二）」16-2 錄影逐字稿（whisper large-v3-turbo，58:02）、黑板影格與 `Thornton & Marion`（5th ed.）§11.11 整理。*

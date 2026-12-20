---
course: 電磁學（三）
episode: 143
lecture: 15-1 電偶極輻射
date: 2022-01-07
video: https://www.youtube.com/watch?v=rVa2LnfQteM
notes: 143-electric-dipole-radiation.md
---

← 上一集：[142（輻射場的表示式與電偶極輻射）](142-radiation-fields-and-electric-dipole.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[144（電偶極輻射（續））](144-electric-dipole-radiation-2.md) →

# 第 143 集：15-1 電偶極輻射

- **影片**：[中興大學物理系 電磁學(三)15-1電偶極輻射](https://www.youtube.com/watch?v=rVa2LnfQteM)（片長 `1:08:27`，上傳日期 `2022-01-07`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §11.1.2（pp. 467–470，振盪電偶極之推遲純量勢與向量勢展開，Eqs. 11.7–11.15）
- **主要內容**：利用局域電荷守恆與單位台階函數 $\Theta$ 湊出振盪電偶極的電流密度 $\vec{J}\left(\vec{r},t\right)$，寫下羅倫茲規範下的精確推遲勢 $\phi$ 與 $\vec{A}$；系統闡述有限尺度時變源輻射問題的**三個特徵長度**（源線度 $s$、波長 $\lambda \sim c/\omega$、觀測距離 $r$）與**三個空間區域**（近區、中區、遠區／輻射區）；最後在 $s \ll \lambda \ll r$ 近似下，完整對純量勢 $\phi\left(\vec{r},t\right)$ 的分母與餘弦推遲相位作泰勒展開，導出電偶極推遲純量勢的領先近似式。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段安靜書寫冗長泰勒展開式期間 Whisper 產生靜默幻覺（如 `16:01–17:31`、`33:57`、`37:30`、`39:59`、`42:56–44:56`、`56:57–1:00:23`、`1:04:42` 之「中文字幕提供」「請不吝點讚訂閱」「明鏡需要您的支持」「謝謝觀看」等）。各段展開結果、符號當場更正（`12:09` 字跡潦草重寫、`53:32` 學生指正正負號翻轉）與八項相消後剩四項合併約去分母 $2$ 等細節皆由講者口述核實，與 Griffiths Eq. 11.12 完全一致。

---

## 一、振盪電偶極的源分布 $\rho, \vec{J}$ 與精確推遲勢

### 1.1 以局域電荷守恆與台階函數構造電流密度 $\vec{J}$

[▶ 00:00](https://youtu.be/rVa2LnfQteM?t=0) 承第 142 集設定（全程使用實數表示法與羅倫茲規範）：於 $z$ 軸上 $z = +\frac{s}{2}$ 與 $z = -\frac{s}{2}$ 兩處分別放置振盪點電荷 $+q\left(t\right) = q_0\cos\left(\omega t\right)$ 與 $-q\left(t\right) = -q_0\cos\left(\omega t\right)$，電偶極矩振幅 $p_0 = q_0 s$。其體電荷密度為：

$$\rho\left(\vec{r},t\right) = q_0\cos\left(\omega t\right)\,\delta\left(x\right)\delta\left(y\right)\left[\delta\left(z - \frac{s}{2}\right) - \delta\left(z + \frac{s}{2}\right)\right]$$

[▶ 02:05](https://youtu.be/rVa2LnfQteM?t=125) 電流只沿 $z$ 軸在兩電荷之間來回流動，故 $\vec{J}\left(\vec{r},t\right) = J_z\left(\vec{r},t\right)\vec{e}_z$。由局域電荷守恆（連續性方程）$\dfrac{\partial\rho}{\partial t} + \dfrac{\partial J_z}{\partial z} = 0$，計算：

$$\frac{\partial\rho}{\partial t} = -q_0\omega\sin\left(\omega t\right)\,\delta\left(x\right)\delta\left(y\right)\left[\delta\left(z - \frac{s}{2}\right) - \delta\left(z + \frac{s}{2}\right)\right]$$

[▶ 03:41](https://youtu.be/rVa2LnfQteM?t=221) 設 $J_z\left(\vec{r},t\right) = -q_0\omega\sin\left(\omega t\right)\,\delta\left(x\right)\delta\left(y\right)\,j_z\left(z\right)$，則 $j_z\left(z\right)$ 須滿足：

$$\frac{dj_z\left(z\right)}{dz} = \delta\left(z + \frac{s}{2}\right) - \delta\left(z - \frac{s}{2}\right)$$

[▶ 05:17](https://youtu.be/rVa2LnfQteM?t=317) 利用**單位台階函數**（unit step function）$\Theta\left(z - z_0\right)$（$z < z_0$ 為 $0$、$z > z_0$ 為 $1$，其一階導數為 $\delta\left(z - z_0\right)$），立刻湊出矩形脈衝函數 $j_z\left(z\right) = \Theta\left(z + \frac{s}{2}\right) - \Theta\left(z - \frac{s}{2}\right)$，亦即在 $-\frac{s}{2} < z < +\frac{s}{2}$ 區間內為常數 $1$、區間外恆為 $0$：

$$\vec{J}\left(\vec{r},t\right) = \begin{cases} -q_0\omega\sin\left(\omega t\right)\,\delta\left(x\right)\delta\left(y\right)\vec{e}_z, & -\dfrac{s}{2} < z < \dfrac{s}{2} \\ \vec{0}, & \text{其餘 }z \end{cases}$$

### 1.2 羅倫茲規範下的精確推遲勢 $\phi$ 與 $\vec{A}$

[▶ 07:53](https://youtu.be/rVa2LnfQteM?t=473) 將上述 $\rho$ 與 $\vec{J}$ 分別代入第 141 集推遲勢公式，利用 $\delta$ 函數完成三重積分（其中 $\vec{A}$ 之 $x', y'$ 積分消去，$z'$ 僅於 $\left[-s/2, s/2\right]$ 積分）：

$$\phi\left(\vec{r},t\right) = \frac{q_0}{4\pi\varepsilon_0}\left\{\frac{\cos\left[\omega\left(t - \dfrac{\left|\vec{r} - \frac{s}{2}\vec{e}_z\right|}{c}\right)\right]}{\left|\vec{r} - \frac{s}{2}\vec{e}_z\right|} - \frac{\cos\left[\omega\left(t - \dfrac{\left|\vec{r} + \frac{s}{2}\vec{e}_z\right|}{c}\right)\right]}{\left|\vec{r} + \frac{s}{2}\vec{e}_z\right|}\right\}$$

$$\vec{A}\left(\vec{r},t\right) = -\frac{\mu_0 q_0\omega}{4\pi}\vec{e}_z\int_{-s/2}^{s/2}\frac{\sin\left[\omega\left(t - \dfrac{\left|\vec{r} - z'\vec{e}_z\right|}{c}\right)\right]}{\left|\vec{r} - z'\vec{e}_z\right|}\,dz'$$

（`12:09` 學生針對 $\partial_t\rho$ 中 $q_0\omega\sin\left(\omega t\right)$ 字跡提問，講者坦承板書潦草並重寫釐清。）

---

## 二、電磁輻射的三個特徵長度與三個空間區域

[▶ 14:44](https://youtu.be/rVa2LnfQteM?t=884)–[▶ 33:16](https://youtu.be/rVa2LnfQteM?t=1996) 講者強調：切勿將精確的 $\phi, \vec{A}$ 未經化簡就直接取梯度與時間偏微，必須在推導過程中即依據小參數做近似，隨手捨去對輻射場無貢獻的高階項。為此，先剖析任何有限空間分布之單頻時變源（非單頻者可由線性疊加組成）必然具備的**三個特徵長度尺度**：

1. **源的空間線度 $s$**：場源 $\rho, \vec{J}$ 非零區域的尺寸（本例即電偶極長度 $s$）。為逼近理想電偶極，取 $s$ 為三者中**最短**者（$s \ll \lambda$）。
2. **電磁波波長 $\lambda$**：由振盪角頻率 $\omega$ 決定，$\lambda = \dfrac{2\pi c}{\omega}$；估計數量級時常以約化波長 $\dfrac{c}{\omega} = \dfrac{1}{k} = \dfrac{\lambda}{2\pi}$ 代表之。
3. **場點到源點的相對距離 $\mathscr{R} = \left|\vec{r} - \vec{r}'\right|$**：本例中將電偶極中心置於原點，故退化為場點距原點之距離 $r = \left|\vec{r}\right|$。

在已確定 $s \ll \lambda$ 的前提下，依 $r$ 與 $\lambda$ 的相對大小將空間劃分為**三個區域**：

| 空間區域 | 尺度條件 | 數學與物理特徵 |
| :--- | :--- | :--- |
| **近區（Near zone）** | $s \ll r \ll \lambda$ | 距源極近，靜場／感應場主導 |
| **中區（Intermediate zone）** | $r \sim \lambda$ | 缺乏 $r/\lambda$ 或 $\lambda/r$ 小參數，數學公式最繁複 |
| **遠區／輻射區（Far / Radiation zone）** | $s \ll \lambda \ll r$ | **本課程焦點**！探測輻射場之區域，具備小參數 $s/r \ll 1$、$\omega s/c \ll 1$ 與 $\lambda/r \ll 1$ |

---

## 三、遠區近似下純量勢 $\phi\left(\vec{r},t\right)$ 的泰勒展開

[▶ 34:27](https://youtu.be/rVa2LnfQteM?t=2067) 鎖定輻射區（$s \ll \dfrac{c}{\omega} \ll r$），將 $\phi\left(\vec{r},t\right)$ 的兩項同步作近似展開（定義球座標極角 $\theta$ 為 $\vec{r}$ 與 $+z$ 軸之夾角，故 $\vec{r}\cdot\vec{e}_z = r\cos\theta$）。

### 3.1 分母的展開（小參數 $s/r \ll 1$）

[▶ 38:00](https://youtu.be/rVa2LnfQteM?t=2280) 兩項分母（上號對應 $-\frac{s}{2}\vec{e}_z$，下號對應 $+\frac{s}{2}\vec{e}_z$）一併展開：

$$\left|\vec{r} \mp \frac{s}{2}\vec{e}_z\right|^{-1} = \left(r^2 \mp r s\cos\theta + \frac{s^2}{4}\right)^{-1/2} = \frac{1}{r}\left(1 \mp \frac{s}{r}\cos\theta + \frac{s^2}{4r^2}\right)^{-1/2}$$

利用 $\left(1 + x\right)^{-1/2} = 1 - \frac{1}{2}x + \cdots$，保留至 $s/r$ 的一階項（暫捨 $\left(s/r\right)^2$ 高階項）：

$$\frac{1}{\left|\vec{r} \mp \frac{s}{2}\vec{e}_z\right|} \approx \frac{1}{r}\left(1 \pm \frac{s}{2r}\cos\theta\right)$$

### 3.2 分子餘弦函數的展開（小參數 $s/r \ll 1$ 與 $\omega s/c \ll 1$）

[▶ 45:26](https://youtu.be/rVa2LnfQteM?t=2726) 先展開推遲時刻中的距離因子（此次為正 $\frac{1}{2}$ 次方）：

$$\left|\vec{r} \mp \frac{s}{2}\vec{e}_z\right| = r\left(1 \mp \frac{s}{r}\cos\theta + \frac{s^2}{4r^2}\right)^{1/2} \approx r \mp \frac{s}{2}\cos\theta$$

代入餘弦引數中（記 $u \equiv \omega\left(t - \dfrac{r}{c}\right)$）：

$$\omega\left(t - \frac{\left|\vec{r} \mp \frac{s}{2}\vec{e}_z\right|}{c}\right) \approx \omega\left(t - \frac{r}{c}\right) \pm \frac{\omega s}{2c}\cos\theta = u \pm \frac{\omega s}{2c}\cos\theta$$

[▶ 50:06](https://youtu.be/rVa2LnfQteM?t=3006)–[▶ 56:27](https://youtu.be/rVa2LnfQteM?t=3387) 套用餘弦和差角公式 $\cos\left(\alpha \pm \beta\right) = \cos\alpha\cos\beta \mp \sin\alpha\sin\beta$（`53:32` 學生當場指正黑板 $\pm/\mp$ 上下顛倒，講者立即核對小抄更正）：

$$\cos\left(u \pm \frac{\omega s}{2c}\cos\theta\right) = \cos u\,\cos\left(\frac{\omega s}{2c}\cos\theta\right) \mp \sin u\,\sin\left(\frac{\omega s}{2c}\cos\theta\right)$$

因 $s \ll \dfrac{c}{\omega}$，故 $\dfrac{\omega s}{2c}\cos\theta$ 為小參數，套用 $\cos y \approx 1$（捨去 $O\left(y^2\right)$）與 $\sin y \approx y$（捨去 $O\left(y^3\right)$）：

$$\cos\left[\omega\left(t - \frac{\left|\vec{r} \mp \frac{s}{2}\vec{e}_z\right|}{c}\right)\right] \approx \cos\left[\omega\left(t - \frac{r}{c}\right)\right] \mp \frac{\omega s}{2c}\cos\theta\,\sin\left[\omega\left(t - \frac{r}{c}\right)\right]$$

### 3.3 合併分子分母：八項展開、四項對銷、四項合併

[▶ 1:00:53](https://youtu.be/rVa2LnfQteM?t=3653)–[▶ 1:07:22](https://youtu.be/rVa2LnfQteM?t=4042) 將兩項的分子與分母乘積相減：

$$\phi\left(\vec{r},t\right) \approx \frac{q_0}{4\pi\varepsilon_0 r}\left[\left(1 + \frac{s}{2r}\cos\theta\right)\left(\cos u - \frac{\omega s}{2c}\cos\theta\sin u\right) - \left(1 - \frac{s}{2r}\cos\theta\right)\left(\cos u + \frac{\omega s}{2c}\cos\theta\sin u\right)\right]$$

展開後共有 8 項：
- 偶對稱項（$\cos u$ 與 $-\frac{\omega s^2}{4cr}\cos^2\theta\sin u$）兩兩相減直接**對銷為零**（4 項消失）；
- 奇對稱項兩兩同號相加，係數乘以 $2$ 恰消去分母的 $2$（4 項合併為 2 項）；
- 再代入電偶極矩振幅 $p_0 = q_0 s$，即得電偶極推遲純量勢（對應 Griffiths Eq. 11.12）：

$$\phi\left(\vec{r},t\right) \approx \frac{p_0\cos\theta}{4\pi\varepsilon_0 r}\left[\frac{1}{r}\cos\left(\omega\left(t - \frac{r}{c}\right)\right) - \frac{\omega}{c}\sin\left(\omega\left(t - \frac{r}{c}\right)\right)\right]$$

（其中第一項隨 $1/r^2$ 衰減，對應靜電偶極勢的推遲推廣；第二項隨 $1/r$ 衰減，正是遠區輻射場的關鍵貢獻。向量勢 $\vec{A}$ 的近似與輻射場 $\vec{E}, \vec{B}$ 留待第 144 集接續完成。）

---

## 四、本集重點總整理

| 主題 | 核心公式與結論 |
| :--- | :--- |
| 振盪電偶極電流密度 | $\vec{J}\left(\vec{r},t\right) = -q_0\omega\sin\left(\omega t\right)\delta\left(x\right)\delta\left(y\right)\left[\Theta\left(z+\frac{s}{2}\right)-\Theta\left(z-\frac{s}{2}\right)\right]\vec{e}_z$ |
| 三個特徵長度 | 源尺度 $s$、波長 $\lambda = 2\pi c/\omega$（數量級 $c/\omega$）、觀測距離 $r$ |
| 三個空間區域（$s \ll \lambda$） | 近區 $r \ll \lambda$、中區 $r \sim \lambda$、遠區／輻射區 $r \gg \lambda \gg s$ |
| 電偶極推遲純量勢 | $\phi\left(\vec{r},t\right) \approx \dfrac{p_0\cos\theta}{4\pi\varepsilon_0 r}\left[\dfrac{1}{r}\cos\left(\omega\left(t - \dfrac{r}{c}\right)\right) - \dfrac{\omega}{c}\sin\left(\omega\left(t - \dfrac{r}{c}\right)\right)\right]$ |

---

## 五、待確認事項

無（本集所有推導、符號與正負號均與逐字稿及 Griffiths §11.1.2 Eq. 11.12 完全吻合；待第 144 集完稿後將補齊下一集導覽列連結）。

---

← 上一集：[142（輻射場的表示式與電偶極輻射）](142-radiation-fields-and-electric-dipole.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[144（電偶極輻射（續））](144-electric-dipole-radiation-2.md) →

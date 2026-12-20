---
course: 電磁學（一）（中興大學物理系）
episode: 6
lecture: 電磁學（一）2-3 數學工具（三維空間正交座標系續）
date: 2020-09-15（YouTube 上傳日）
video: https://youtu.be/gb6vGWt7x80
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.4.1（p. 38）、§1.4.2（p. 43）、Appendix A.2（p. 575）（PDF pp. 57, 62, 594）
---

# 第 6 集 · 電磁學（一）2-3：球座標的代數法、圓柱座標、體積元與 Jacobian [▶ 影片](https://youtu.be/gb6vGWt7x80)

← 上一集：[005（三維空間一般正交座標系）](005-general-orthogonal-coordinates.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[007（梯度、散度）](007-gradient-and-divergence.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 6 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（50:41，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.4.1–1.4.2、Appendix A.2（課本 pp. 38–45, 575；PDF pp. 57–64, 594）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將本集常見術語聽錯如下——「純代數法」→ 存在數法／戴术法／存代數法、「偏微」→ 片维／偏围／篇尾、「度規」→ 度歸、「常純量場」→ 長存量長／長重量長、「均勻向量場」→ 均勻向量上／均勻項兩項、「單位向量」→ 單位上／單位效量、「直角座標系」→ 直角多標器／直角度標示／直角坐標器、「球座標系」→ 求作標系／三櫃球桌標系／三美秀座標系、「圓柱座標系」→ 原柱／原路坐標系、「正交」→ 正教、「$h_r$」→ H2、「$\vec{e}_r$」→ 一二、「$\phi$」→ V／P／C／差／Facial、「$h_\theta = r$」→ 等於小2、「這一票」→ 這個加坡、「心算」→ 細算、「微分知識」→ 微分之续／微分器／微分数、「子午線」→ 子五線、「經線／經度」→ 金線／精度、「平躺」→ 平衡、「三重積」→ 三重機、「三階行列式」→ 三接行列式、「體積元」→ 體積圓／體積遠／devolume、「Jacobian（雅可比）因子」→ 亚扣比因子／Yakobi因子／勾比、「旋度」→ 懸度、「習題」→ 習慣、「右手性」→ 右手信、「$\sin\theta$」→ 3Z。另外 `03:43–05:43`、`09:51`、`11:58`、`15:02`、`18:50`、`20:51–25:15`（含「鮮魚」一段亂碼）、`32:11–33:41`、`36:40–37:33`（含「明镜与点点」廣告詞）、`41:19–42:49`、`46:38` 為板書空檔的 whisper 靜音幻覺字幕，正文略過。

> 上一集用**看圖法**（幾何法）求出球座標的度規 $h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$。這一集改用**純代數法**重做一次：把 $\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z$ 對 $r, \theta, \phi$ 偏微分，取長度得度規，順便得到 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 和 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 的關係式，再用幾何圖像驗證。接著簡介**圓柱座標系**（$h$ 和單位向量留作習題）。最後回頭看球座標的**體積元**：$dV = r^2\sin\theta\,dr\,d\theta\,d\phi$，並把三重積寫成**三階行列式**，說明這就是體積元轉換裡的 **Jacobian 因子**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：直角座標與看圖法的結論](#1-複習直角座標與看圖法的結論)
- [2. 純代數法求球座標的度規與單位向量](#2-純代數法求球座標的度規與單位向量)
  - [2.1 r 方向](#21-r-方向)
  - [2.2 θ 方向](#22-θ-方向)
  - [2.3 φ 方向](#23-φ-方向)
  - [2.4 用幾何驗證代數結果](#24-用幾何驗證代數結果)
  - [2.5 兩種方法的優缺點](#25-兩種方法的優缺點)
- [3. 三維圓柱座標系](#3-三維圓柱座標系)
- [4. 球座標的體積元與 Jacobian 因子](#4-球座標的體積元與-jacobian-因子)
  - [4.1 體積元：直角 vs 球座標](#41-體積元直角-vs-球座標)
  - [4.2 三重積寫成三階行列式](#42-三重積寫成三階行列式)
  - [4.3 Jacobian 因子的值](#43-jacobian-因子的值)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 複習：直角座標、球座標看圖法的結論；$\vec{e}_r$ 是非均勻向量場 | [▶ 00:00](https://youtu.be/gb6vGWt7x80?t=0) | §1.4.1（p. 38） |
| 純代數法：$h_r$、$\vec{e}_r$ | [▶ 06:13](https://youtu.be/gb6vGWt7x80?t=373) | §1.4.1 Eq. (1.64)、(1.65) |
| 純代數法：$h_\theta$、$\vec{e}_\theta$ | [▶ 15:50](https://youtu.be/gb6vGWt7x80?t=950) | §1.4.1 Eq. (1.64)、(1.66) |
| 純代數法：$h_\phi$、$\vec{e}_\phi$；幾何驗證 | [▶ 26:06](https://youtu.be/gb6vGWt7x80?t=1566) | §1.4.1 Eq. (1.64)、(1.67) |
| 三維圓柱座標系（簡介，留作習題） | [▶ 34:11](https://youtu.be/gb6vGWt7x80?t=2051) | §1.4.2（p. 43）Eq. (1.74)–(1.78) |
| 球座標體積元、三階行列式、Jacobian 因子 | [▶ 38:03](https://youtu.be/gb6vGWt7x80?t=2283) | §1.4.1 Eq. (1.69)；Jacobian 課本未提 |

---

## 1. 複習：直角座標與看圖法的結論

[▶ 00:00](https://youtu.be/gb6vGWt7x80?t=0)

上一集講完一般正交座標系後，開始舉具體例子：

- **三維直角座標系**：最樸素、最簡單、大家最先學到的。三個度規 $h_x = h_y = h_z = 1$，是常數，所以是**常純量場**；三個單位向量 $\vec{e}_x, \vec{e}_y, \vec{e}_z$（或 $\vec{e}_1, \vec{e}_2, \vec{e}_3$）方向處處不變，是**均勻向量場**（[▶ 00:31](https://youtu.be/gb6vGWt7x80?t=31)）。
- **三維球座標系**（看圖法）（[▶ 01:01](https://youtu.be/gb6vGWt7x80?t=61)）：
  - $h_r = 1$，恆定不變，是常純量場。
  - $h_\theta = r$、$h_\phi = r\sin\theta$ 是**非均勻**的：在不同地方數值不同。

**$\vec{e}_r$ 是非均勻向量場**（[▶ 01:32](https://youtu.be/gb6vGWt7x80?t=92)）：

- $\vec{e}_r$ 已確定是單位向量，所以在每個空間點上長度永遠是 1，這不會變。
- 但方向會變。畫兩個空間點，它們和原點的連線與 $z$ 軸的夾角分別是 $\theta_1$、$\theta_2$，夾角不同，兩點的 $\vec{e}_r$ 方向就不同（[▶ 02:04](https://youtu.be/gb6vGWt7x80?t=124)）。
- 所以 $\vec{e}_r$ 是非均勻向量場。請大家自己用看圖法檢驗 $\vec{e}_\theta$、$\vec{e}_\phi$ 也是非均勻向量場（[▶ 02:34](https://youtu.be/gb6vGWt7x80?t=154)）；代數法講完後會回頭看（見 2.4）。

看圖法唯一的缺點：畫圖技巧不夠好，在紙上畫三維圖沒有立體感，自己都看不懂，就沒辦法分析。所以接下來介紹**純代數法**（[▶ 03:06](https://youtu.be/gb6vGWt7x80?t=186)）。

---

## 2. 純代數法求球座標的度規與單位向量

[▶ 06:13](https://youtu.be/gb6vGWt7x80?t=373)

純代數法沒有畫圖的問題，但缺點是**沒有直觀**（[▶ 06:13](https://youtu.be/gb6vGWt7x80?t=373)）。先看 $r$ 軸，懂了就能舉一反三做 $\theta$ 軸和 $\phi$ 軸。

**出發點**（[▶ 07:14](https://youtu.be/gb6vGWt7x80?t=434)）：在最樸素的直角座標系中，

$$
\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z \qquad \left(\text{或寫 } x_1\vec{e}_1 + x_2\vec{e}_2 + x_3\vec{e}_3\right)
$$

再代入球座標的定義（上一集，Griffiths Eq. 1.62）（[▶ 07:46](https://youtu.be/gb6vGWt7x80?t=466)）：

$$
x = r\sin\theta\cos\phi, \qquad y = r\sin\theta\sin\phi, \qquad z = r\cos\theta
$$

$$
\vec{r} = r\sin\theta\cos\phi\,\vec{e}_x + r\sin\theta\sin\phi\,\vec{e}_y + r\cos\theta\,\vec{e}_z
$$

### 2.1 r 方向

[▶ 06:43](https://youtu.be/gb6vGWt7x80?t=403)

沿 $r$ 軸走：$\theta$、$\phi$ 不變，只有 $r$ 從 $r$ 變到 $r + dr$。由微分知識：

$$
d\vec{r}^{\left(r\right)} = \left(\frac{\partial\vec{r}}{\partial r}\right)_{\theta, \phi} dr
$$

這是**偏微分**：$\theta$、$\phi$ 固定不動，只對 $r$ 偏微，不能搞錯（[▶ 07:14](https://youtu.be/gb6vGWt7x80?t=434)）。

**偏微到哪些東西**（[▶ 08:16](https://youtu.be/gb6vGWt7x80?t=496)）：

- $\theta$、$\phi$ 固定，所以 $\sin\theta\cos\phi$ 這些是常數，只有 $r$ 被偏微到。
- **觀念上要注意**：括號裡**所有**東西都要被偏微到，包括 $\vec{e}_x, \vec{e}_y, \vec{e}_z$。是常數的偏微等於零可以不管，但觀念上它們都要被偏微（[▶ 08:50](https://youtu.be/gb6vGWt7x80?t=530)）。
- 用乘積法則，三項各有「對係數偏微」和「對單位向量偏微」兩部分，一共**六項**（[▶ 09:21](https://youtu.be/gb6vGWt7x80?t=561)）。
- 後三項是對 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 偏微。直角座標系的重大特色：這三個是**均勻向量場**（常向量場），偏微都是零（[▶ 10:34](https://youtu.be/gb6vGWt7x80?t=634)）。所以只剩前三項（[▶ 11:05](https://youtu.be/gb6vGWt7x80?t=665)）：

$$
\frac{\partial\vec{r}}{\partial r} = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z
$$

**取長度得 $h_r$**（[▶ 12:58](https://youtu.be/gb6vGWt7x80?t=778)）：依度規定義 $\dfrac{\partial\vec{r}}{\partial r} = h_r\,\vec{e}_r$，所以 $h_r = \left|\dfrac{\partial\vec{r}}{\partial r}\right|$。向量的長度 $=$ 它和自己內積再開根號（[▶ 13:28](https://youtu.be/gb6vGWt7x80?t=808)）。因為 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 各自歸一、兩兩正交，內積的交叉項全消失，只剩平方項，可以心算（[▶ 13:58](https://youtu.be/gb6vGWt7x80?t=838)）：

$$
\left|\frac{\partial\vec{r}}{\partial r}\right|^2 = \sin^2\theta\cos^2\phi + \sin^2\theta\sin^2\phi + \cos^2\theta = \sin^2\theta + \cos^2\theta = 1
$$

所以（[▶ 14:29](https://youtu.be/gb6vGWt7x80?t=869)）：

$$
h_r = 1, \qquad \vec{e}_r = \frac{\partial\vec{r}}{\partial r} = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z
$$

代數法立刻順便得到了 $\vec{e}_r$ 和 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 的關係式。

### 2.2 θ 方向

[▶ 15:50](https://youtu.be/gb6vGWt7x80?t=950)

沿 $\theta$ 軸（或和它平行的曲線）走：$r$、$\phi$ 不動，$\theta$ 從 $\theta$ 變到 $\theta + d\theta$（[▶ 16:20](https://youtu.be/gb6vGWt7x80?t=980)）：

$$
d\vec{r}^{\left(\theta\right)} = \left(\frac{\partial\vec{r}}{\partial\theta}\right)_{r, \phi} d\theta
$$

偏微一樣有六項（[▶ 17:10](https://youtu.be/gb6vGWt7x80?t=1030)）。$\cos\theta$ 微成 $-\sin\theta$，所以 $z$ 分量有負號（[▶ 17:49](https://youtu.be/gb6vGWt7x80?t=1069)）；對 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 偏微的三項，因為是均勻向量場，都是零（[▶ 18:22](https://youtu.be/gb6vGWt7x80?t=1102)）：

$$
\frac{\partial\vec{r}}{\partial\theta} = r\cos\theta\cos\phi\,\vec{e}_x + r\cos\theta\sin\phi\,\vec{e}_y - r\sin\theta\,\vec{e}_z
$$

依定義 $\dfrac{\partial\vec{r}}{\partial\theta} = h_\theta\,\vec{e}_\theta$，$\vec{e}_\theta$ 長度為 1，所以 $h_\theta$ 就是上式的長度（[▶ 19:49](https://youtu.be/gb6vGWt7x80?t=1189)）。一樣交叉項為零、只剩平方項，心算（[▶ 20:20](https://youtu.be/gb6vGWt7x80?t=1220)）：

$$
\left|\frac{\partial\vec{r}}{\partial\theta}\right|^2 = r^2\cos^2\theta\left(\cos^2\phi + \sin^2\phi\right) + r^2\sin^2\theta = r^2
$$

所以 $h_\theta = r$。把 $h_\theta$ 除掉，剩下的就是 $\vec{e}_\theta$（[▶ 20:51](https://youtu.be/gb6vGWt7x80?t=1251)）：

$$
h_\theta = r, \qquad \vec{e}_\theta = \cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z
$$

### 2.3 φ 方向

[▶ 26:06](https://youtu.be/gb6vGWt7x80?t=1566)

沿 $\phi$ 方向走：$r$、$\theta$ 不變，$\phi$ 從 $\phi$ 變到 $\phi + d\phi$：

$$
d\vec{r}^{\left(\phi\right)} = \left(\frac{\partial\vec{r}}{\partial\phi}\right)_{r, \theta} d\phi
$$

本來偏微有六項，但 $z$ 分量 $r\cos\theta$ 裡沒有 $\phi$，所以只有五項；對單位向量偏微的三項又都是零，只剩兩項（[▶ 26:36](https://youtu.be/gb6vGWt7x80?t=1596)）：

$$
\frac{\partial\vec{r}}{\partial\phi} = -r\sin\theta\sin\phi\,\vec{e}_x + r\sin\theta\cos\phi\,\vec{e}_y
$$

取長度（[▶ 27:09](https://youtu.be/gb6vGWt7x80?t=1629)）：

$$
\left|\frac{\partial\vec{r}}{\partial\phi}\right|^2 = r^2\sin^2\theta\left(\sin^2\phi + \cos^2\phi\right) = r^2\sin^2\theta
$$

開根號時 $r \geq 0$、$0 \leq \theta \leq \pi$ 使 $\sin\theta \geq 0$，所以長度是 $r\sin\theta$。除掉它得 $\vec{e}_\phi$（[▶ 27:40](https://youtu.be/gb6vGWt7x80?t=1660)；老師這裡先多寫了一個 $d\phi$，隨即更正）：

$$
h_\phi = r\sin\theta, \qquad \vec{e}_\phi = -\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y
$$

（$h_\phi$ 開根號時 $\sin\theta \geq 0$ 這一步是筆記補上的說明，逐字稿只說「取絕對值得出來」。）

### 2.4 用幾何驗證代數結果

**$\vec{e}_\phi$ 為什麼平躺在 $xy$ 平面**（[▶ 28:11](https://youtu.be/gb6vGWt7x80?t=1691)）：代數結果裡 $\vec{e}_\phi$ 沒有 $\vec{e}_z$ 分量。幾何上：$\vec{e}_\phi$ 是 $d\vec{r}$ 沿第三方向走的方向，$r$、$\theta$ 不變，只有 $\phi$ 變。用地球來想：距離不變、緯度不變，**只有經度在變**（[▶ 28:42](https://youtu.be/gb6vGWt7x80?t=1722)），所以是沿著緯線（和赤道平行的圓）走，當然平躺在和 $xy$ 平面平行的平面上。從上往下俯瞰投影到 $xy$ 平面，就能看出為什麼是 $-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y$ 這個組合（[▶ 29:12](https://youtu.be/gb6vGWt7x80?t=1752)）。

**$\vec{e}_\theta$ 的 $z$ 分量為什麼是 $-\sin\theta$**（[▶ 29:43](https://youtu.be/gb6vGWt7x80?t=1783)）：$\vec{e}_\theta$ 沿著**子午線**（經線）的切線方向。畫一條經線和赤道：和經線相切的方向有往 $-z$ 的分量。切線和水平面的夾角也是 $\theta$，所以切線和 $-z$ 方向的夾角是 $\dfrac{\pi}{2} - \theta$；投影到 $z$ 方向要乘上這個夾角的 $\cos$，得 $\cos\left(\dfrac{\pi}{2} - \theta\right) = \sin\theta$，方向向下，所以是 $-\sin\theta$（[▶ 30:14](https://youtu.be/gb6vGWt7x80?t=1814)）。$x$、$y$ 分量一樣從上往下俯瞰、投影到 $xy$ 平面來分析，請自己想（[▶ 30:46](https://youtu.be/gb6vGWt7x80?t=1846)）。

> 以下**不是逐字稿內容**，是依 2.1–2.3 的式子補充的觀察：$\vec{e}_r$、$\vec{e}_\theta$、$\vec{e}_\phi$ 的分量都含 $\theta$ 或 $\phi$，所以它們在不同空間點方向不同，確實都是**非均勻向量場**，呼應第 1 節要大家用看圖法檢驗的事。

【課本補充】Griffiths 4th Ed. §1.4.1 Eq. (1.64) 列出同樣三個關係式（課本記號 $\hat{r}, \hat{\theta}, \hat{\phi}$ 和 $\hat{x}, \hat{y}, \hat{z}$），Eq. (1.65)–(1.67) 是 $dl_r = dr$、$dl_\theta = r\,d\theta$、$dl_\phi = r\sin\theta\,d\phi$，對應本課 $h_r, h_\theta, h_\phi$。課本只列結果，沒有用偏微分推導。

### 2.5 兩種方法的優缺點

[▶ 31:24](https://youtu.be/gb6vGWt7x80?t=1884)

| 方法 | 優點 | 缺點 |
|---|---|---|
| 看圖法（幾何法） | 有直觀 | 三維圖畫不好就看不懂 |
| 純代數法 | 不怕圖畫不好；順便得到 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 和 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 的關係 | 缺乏直觀 |

老師結論：**兩種方法都要會**。

---

## 3. 三維圓柱座標系

[▶ 34:11](https://youtu.be/gb6vGWt7x80?t=2051)

只做簡單介紹，三個度規和單位向量**留作習題**。

- 三維圓柱座標系 $=$ 平面極座標 $+$ 一個垂直於該平面的 $z$ 軸。會平面極座標，圓柱座標就不難。
- **定義**（[▶ 34:44](https://youtu.be/gb6vGWt7x80?t=2084)）：$\left(q_1, q_2, q_3\right) = \left(s, \phi, z\right)$。
  - $s$：點投影到 $xy$ 平面後到原點的距離；
  - $\phi$：和 $x$ 軸的夾角，**就是球座標裡的 $\phi$**（[▶ 35:16](https://youtu.be/gb6vGWt7x80?t=2116)）；
  - $z$：就是直角座標的第三個座標。

$$
x = s\cos\phi, \qquad y = s\sin\phi, \qquad z = z
$$

反過來：

$$
s = \sqrt{x^2 + y^2}, \qquad \phi = \tan^{-1}\left(\frac{y}{x}\right), \qquad z = z
$$

其中 $z = z$「很無聊、很簡單」。三個度規、三個單位向量和 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 的關係，用純代數法自己弄出來；$\vec{e}_z$ 就是 $\vec{e}_z$（[▶ 35:47](https://youtu.be/gb6vGWt7x80?t=2147)）。

> 以下**不是逐字稿內容**，是照第 2 節純代數法推論的習題答案：
> $\vec{r} = s\cos\phi\,\vec{e}_x + s\sin\phi\,\vec{e}_y + z\,\vec{e}_z$。
> - $\dfrac{\partial\vec{r}}{\partial s} = \cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y$，長度 1：$h_s = 1$，$\vec{e}_s = \cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y$。
> - $\dfrac{\partial\vec{r}}{\partial\phi} = -s\sin\phi\,\vec{e}_x + s\cos\phi\,\vec{e}_y$，長度 $s$：$h_\phi = s$，$\vec{e}_\phi = -\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y$（和球座標的 $\vec{e}_\phi$ 相同）。
> - $\dfrac{\partial\vec{r}}{\partial z} = \vec{e}_z$：$h_z = 1$，$\vec{e}_z = \vec{e}_z$。
>
> 和 Griffiths 4th Ed. §1.4.2 Eq. (1.75)–(1.76) 一致（課本：$dl_s = ds$、$dl_\phi = s\,d\phi$、$dl_z = dz$）。

至此介紹了電磁學最常用的三個正交座標系：直角座標（最樸素、最簡單、最有直觀感、最先學到）、球座標、圓柱座標。

---

## 4. 球座標的體積元與 Jacobian 因子

[▶ 38:03](https://youtu.be/gb6vGWt7x80?t=2283)

### 4.1 體積元：直角 vs 球座標

[▶ 38:35](https://youtu.be/gb6vGWt7x80?t=2315)

依上一集體積元的定義：體積元是三個微小位移向量 $d\vec{r}^{\left(1\right)}, d\vec{r}^{\left(2\right)}, d\vec{r}^{\left(3\right)}$ 張開的平行六面體體積，也就是它們的三重積。本來要取絕對值，但我們選的座標系是**右手性**的，三重積不會是負的，所以不用絕對值（[▶ 39:05](https://youtu.be/gb6vGWt7x80?t=2345)）。

**球座標**：

$$
dV = d\vec{r}^{\left(r\right)}\cdot\left(d\vec{r}^{\left(\theta\right)}\times d\vec{r}^{\left(\phi\right)}\right) = h_r h_\theta h_\phi\,dr\,d\theta\,d\phi\ \vec{e}_r\cdot\left(\vec{e}_\theta\times\vec{e}_\phi\right) = r^2\sin\theta\,dr\,d\theta\,d\phi
$$

**直角座標**（[▶ 39:36](https://youtu.be/gb6vGWt7x80?t=2376)）：

$$
dV = d\vec{r}^{\left(x\right)}\cdot\left(d\vec{r}^{\left(y\right)}\times d\vec{r}^{\left(z\right)}\right) = dx\,dy\,dz\ \vec{e}_x\cdot\left(\vec{e}_y\times\vec{e}_z\right) = dx\,dy\,dz
$$

同一個體積元，在直角座標和球座標各有一個表達式，所以（[▶ 40:11](https://youtu.be/gb6vGWt7x80?t=2411)）：

$$
dx\,dy\,dz = r^2\sin\theta\,dr\,d\theta\,d\phi
$$

可以看成三維體積元從直角座標轉換到球座標的**轉換式**（[▶ 40:41](https://youtu.be/gb6vGWt7x80?t=2441)）。

【課本補充】Griffiths 4th Ed. §1.4.1 Eq. (1.69)：$d\tau = dl_r\,dl_\theta\,dl_\phi = r^2\sin\theta\,dr\,d\theta\,d\phi$（課本用 $d\tau$ 表示體積元）；圓柱座標 Eq. (1.78)：$d\tau = s\,ds\,d\phi\,dz$。

### 4.2 三重積寫成三階行列式

[▶ 43:19](https://youtu.be/gb6vGWt7x80?t=2599)

上週（第 002 集）講過，三個向量的三重積可以寫成**三階行列式**：順序可以循環變化，但不能把其中兩個顛倒，顛倒就多一個負號（[▶ 43:49](https://youtu.be/gb6vGWt7x80?t=2629)）。把三個向量在**直角座標系**中的分量，依序排成第一、二、三列。

三個微分向量在直角座標中的分量（[▶ 44:21](https://youtu.be/gb6vGWt7x80?t=2661)）：因為 $\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z$ 且 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 是常向量，

$$
d\vec{r}^{\left(r\right)} = \frac{\partial\vec{r}}{\partial r}dr = \left(\frac{\partial x}{\partial r}\vec{e}_x + \frac{\partial y}{\partial r}\vec{e}_y + \frac{\partial z}{\partial r}\vec{e}_z\right)dr
$$

先不急著把偏微算出來，就已經得到它在直角座標中的三個分量 $\left(\dfrac{\partial x}{\partial r}, \dfrac{\partial y}{\partial r}, \dfrac{\partial z}{\partial r}\right)dr$（[▶ 44:52](https://youtu.be/gb6vGWt7x80?t=2692)）。$d\vec{r}^{\left(\theta\right)}$、$d\vec{r}^{\left(\phi\right)}$ 同理（[▶ 45:30](https://youtu.be/gb6vGWt7x80?t=2730)；老師兩度漏寫 $dr$、$d\phi$ 隨即補上）。套公式（[▶ 46:04](https://youtu.be/gb6vGWt7x80?t=2764)）：

$$
dV = \begin{vmatrix} \dfrac{\partial x}{\partial r} & \dfrac{\partial y}{\partial r} & \dfrac{\partial z}{\partial r} \\[2mm] \dfrac{\partial x}{\partial\theta} & \dfrac{\partial y}{\partial\theta} & \dfrac{\partial z}{\partial\theta} \\[2mm] \dfrac{\partial x}{\partial\phi} & \dfrac{\partial y}{\partial\phi} & \dfrac{\partial z}{\partial\phi} \end{vmatrix} dr\,d\theta\,d\phi
$$

所以（[▶ 47:41](https://youtu.be/gb6vGWt7x80?t=2861)）：$dx\,dy\,dz = \left(\text{上面的三階行列式}\right) dr\,d\theta\,d\phi$。直角座標的體積元要轉換成球座標的表達式，等於這個行列式乘上 $dq_1\,dq_2\,dq_3 = dr\,d\theta\,d\phi$。這個行列式就是大家以前可能聽過的、體積元轉換式中的 **Jacobian（雅可比）因子**（[▶ 48:12](https://youtu.be/gb6vGWt7x80?t=2892)）：從直角座標轉到球座標的 Jacobian 因子就是這樣來的。

### 4.3 Jacobian 因子的值

[▶ 48:46](https://youtu.be/gb6vGWt7x80?t=2926)

$x, y, z$ 和 $r, \theta, \phi$ 的函數關係（不論從幾何看，或把最原始的代數式當作球座標的定義）都有，代進去就能算出三階行列式的每個元素。算出來（[▶ 49:19](https://youtu.be/gb6vGWt7x80?t=2959)）：

$$
\text{Jacobian（直角 → 球）} = r^2\sin\theta
$$

和 4.1 用度規得到的結果一致。同理，直角座標轉到圓柱座標的 Jacobian 也能算，只等於 $s$（[▶ 49:50](https://youtu.be/gb6vGWt7x80?t=2990)）。

> 以下**不是逐字稿內容**，是依上面的行列式補上的計算：
> 用 2.1–2.3 的偏微分結果（各列就是 $\partial\vec{r}/\partial r$、$\partial\vec{r}/\partial\theta$、$\partial\vec{r}/\partial\phi$ 的分量）：
> $$
> \begin{vmatrix} \sin\theta\cos\phi & \sin\theta\sin\phi & \cos\theta \\ r\cos\theta\cos\phi & r\cos\theta\sin\phi & -r\sin\theta \\ -r\sin\theta\sin\phi & r\sin\theta\cos\phi & 0 \end{vmatrix}
> $$
> 沿第三列展開：
> - 第 $\left(3,1\right)$ 元素 $\times$ 餘因子：$\left(-r\sin\theta\sin\phi\right)\times\left[\sin\theta\sin\phi\cdot\left(-r\sin\theta\right) - \cos\theta\cdot r\cos\theta\sin\phi\right] = \left(-r\sin\theta\sin\phi\right)\left(-r\sin\phi\right) = r^2\sin\theta\sin^2\phi$
> - 第 $\left(3,2\right)$ 元素 $\times$ 餘因子：$\left(r\sin\theta\cos\phi\right)\times\left(-1\right)\left[\sin\theta\cos\phi\cdot\left(-r\sin\theta\right) - \cos\theta\cdot r\cos\theta\cos\phi\right] = \left(r\sin\theta\cos\phi\right)\left(r\cos\phi\right) = r^2\sin\theta\cos^2\phi$
> - 第 $\left(3,3\right)$ 元素為 $0$。
>
> 相加得 $r^2\sin\theta\left(\sin^2\phi + \cos^2\phi\right) = r^2\sin\theta$。
> 圓柱座標：$\begin{vmatrix} \cos\phi & \sin\phi & 0 \\ -s\sin\phi & s\cos\phi & 0 \\ 0 & 0 & 1 \end{vmatrix} = s\cos^2\phi + s\sin^2\phi = s$。

【口頭】[▶ 50:22](https://youtu.be/gb6vGWt7x80?t=3022) 今天講得太慢，純量場的梯度、向量場的散度和旋度只好留到下禮拜講。

---

## 5. 一頁速查表

### 球座標（純代數法）

出發點：$\vec{r} = r\sin\theta\cos\phi\,\vec{e}_x + r\sin\theta\sin\phi\,\vec{e}_y + r\cos\theta\,\vec{e}_z$；**關鍵一步**：對 $q_i$ 偏微時 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 是均勻向量場，偏微為零；長度用「和自己內積再開根號」，交叉項因正交消失。

| 方向 | $\partial\vec{r}/\partial q_i$ | 度規 $h_i$ | 單位向量 $\vec{e}_{q_i}$ |
|---|---|---|---|
| $r$ | $\sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z$ | $1$ | 同左 |
| $\theta$ | $r\left(\cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z\right)$ | $r$ | $\cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z$ |
| $\phi$ | $r\sin\theta\left(-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y\right)$ | $r\sin\theta$ | $-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y$ |

### 圓柱座標（習題答案為推論）

| 方向 | 定義 | 度規 | 單位向量 |
|---|---|---|---|
| $s$ | $x = s\cos\phi$ | $1$ | $\cos\phi\,\vec{e}_x + \sin\phi\,\vec{e}_y$ |
| $\phi$ | $y = s\sin\phi$ | $s$ | $-\sin\phi\,\vec{e}_x + \cos\phi\,\vec{e}_y$ |
| $z$ | $z = z$ | $1$ | $\vec{e}_z$ |

### 體積元與 Jacobian

| 座標系 | 體積元 | 關鍵一步 |
|---|---|---|
| 直角 | $dV = dx\,dy\,dz$ | $\vec{e}_x\cdot\left(\vec{e}_y\times\vec{e}_z\right) = 1$ |
| 球 | $dV = r^2\sin\theta\,dr\,d\theta\,d\phi$ | $h_r h_\theta h_\phi$；右手系三重積 $= +1$ 免絕對值 |
| 圓柱 | $dV = s\,ds\,d\phi\,dz$ | $h_s h_\phi h_z = s$ |
| Jacobian | $dx\,dy\,dz = \left|\dfrac{\partial\left(x, y, z\right)}{\partial\left(q_1, q_2, q_3\right)}\right| dq_1\,dq_2\,dq_3$ | 三重積寫成三階行列式，各列是 $\partial\vec{r}/\partial q_i$ 的直角分量；球 $= r^2\sin\theta$、圓柱 $= s$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 球、圓柱座標的 $h_i$ | 第 007–008 集（曲線座標中的梯度、散度、旋度公式） |
| $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 是非均勻向量場（對座標偏微不為零） | 第 007–008、011 集（向量場微分時單位向量也要被微分） |
| 體積元 $r^2\sin\theta\,dr\,d\theta\,d\phi$ | 第 009–010 集（向量場的積分、散度定理）、第 014 集（三維 Delta 函數） |
| 球座標分離變數 | 第 040–045 集（球座標中解 Laplace 方程、Legendre 多項式） |

---

## 附：本集一句話總結

> **把 $\vec{r} = x\vec{e}_x + y\vec{e}_y + z\vec{e}_z$ 對球座標偏微（直角單位向量是常向量、偏微為零），取長度就得度規 $\left(1, r, r\sin\theta\right)$，除掉長度就得 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$；體積元的三重積寫成三階行列式，正是直角轉球座標的 Jacobian 因子 $r^2\sin\theta$。**

---

*筆記依據中興大學物理系「電磁學（一）」2-3 錄影逐字稿（whisper large-v3-turbo，50:41）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.4.1–1.4.2、Appendix A.2 整理。*

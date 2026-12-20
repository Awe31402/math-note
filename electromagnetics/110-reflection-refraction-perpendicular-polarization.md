---
course: 電磁學（三）（中興大學物理系）
episode: 110
lecture: 電磁學（三）4-1 電磁波在絕緣介質之交界面上的入反折射（續）
date: 2021-10-22（YouTube 上傳日）
video: https://youtu.be/MzGbIAx06R0
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3 Reflection and Transmission at Oblique Incidence（pp. 405–410，Eqs. 9.101–9.110）、Prob. 9.17（p. 411）（PDF pp. 424–430）
---

# 第 110 集 · 電磁學（三）4-1：電磁波在絕緣介質之交界面上的入反折射（續）——更正第 107 集的時間平均、相對相位差從哪來、電場垂直入射平面的情況：兩條連接條件、反射與折射振幅比（Fresnel 公式）、μ₁ ≈ μ₂ 的化簡 [▶ 影片](https://youtu.be/MzGbIAx06R0)

← 上一集：[109（電磁波在絕緣介質之交界面上的入反折射）](109-reflection-refraction-dielectric-interface.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[111（電磁波在絕緣介質之交界面上的入反折射（再續））](111-reflection-refraction-parallel-polarization.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 110 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06` 與第 106 集 `35:25` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（47:14，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**：`23:18`「Institute of Technology」、`23:48`–`24:48`「中文字幕——YK／中文字幕志愿者」、`27:26`、`28:09` 句尾、`29:09`、`33:27`「烤鱼」、`33:57`、`36:48` 句尾、`37:20` 句尾、`46:30`「中文字幕志愿者 李宗盛」——這些時段的板書推導沒有字幕，筆記依前後文與課本補上（標推論）。其餘：「Poynting 向量」→ 楓益廷向量；「二分之一」→ 二分；「向量」→ 上量；「這裡寫錯了」→ 這張目錯了；「單頻」→ 單純／單平／單屏／單憑／單磁／單瓶／單體／單詞；「相對相位角」→ 相對相對整／相對相對角／相对尚未有／相對相位調；「行波」→ 型波／性波／形過／行動／挺多；「繼續往下講」→ 繼續往下降；「複習」→ 數學；「Maxwell 方程」→ Maxwell 方層；「成立」→ 提成；「入反折射的頻率」→ 入反折射的找頻率；「Plane of Incidence」→ Plane of Incidents；「黑板」→ 黑本；「偏振」→ 偏正／偏证／偏鎮／片正／编达；「波行進向量」→ 波移星向量；「平面」→ 層面；「絕緣介質」→ 絕人介質／绝缘界值／绝约介质／绝缘戒指／绝缘解释；「入反折射」→ 路牌交錯；「取成」→ 去成；「指進去」→ 直近直；「入射波」→ 路射波／一路（＝$\vec{E}_{\text{入}}$）；「推導出」→ 推表出／推草出／推到；「兩個角相等」→ 兩個角傷的；「司乃耳定律」→ 思念而定律；「從密介質向疏介質折射」→ 从命介质向肤介质折舌；「複數表示法」→ 复复表示法／负数值表示法；「負實數」→ 複使出；「法拉第定律」→ 法拉基地律／法拉近定律；「$\vec{k}'$、$\vec{k}''$」→ k front／K轉、K兩協；「強度」→ 強柱／正符；「$\epsilon$」→ Y；「導體」→ 島起；「虛部」→ 虛步／虛固；「正實數」→ 正式數；「打個岔」→ 打不差；「取值」→ 曲直／取知；「$\vec{E}_{1\parallel}$」→ 一平书一；「$z = 0$」→ Z等之零；「時變因子」→ 十變因子；「選取」→ 選舉；「教學影片」→ 教学5片；「積分形式」→ 七分形式；「面電荷」→ 面电和；「$E_{\text{反}0}$」→ 一含零；「式子」→ 世子；「振幅比」→ 政府比／正伏比／阵符比；「入射振幅」→ 入社政府／陸社政府；「反射振幅」→ 閃射政府／散社政府；「能量守恆」→ 能量守候；「黑板寫不下」→ 寫不上；「傅立葉定理」→ 負利業定理／副業定義／弗利爾幣；「一般性」→ 遺憾性；「背景知識」→ 背景之事；「黑板」→ 會版；「比值」→ 笔值／笔直；「根號」→ 根帽；「正實的」→ 证实的；「負一」→ 负义；「180 度而已」→ 180多方；「$\tan$」→ tangin／TENGEN；「折射率」→ 折射律；「$\sin\theta_1$」→ 3非常1；「磁性相差不遠」→ 雌性相去不远；「必用」→ 利用；「$\mu_1 = \mu_2$」→ 命1等于命2；「$\sqrt{\ }\cos$」→ 根号扣散；「好加」→ 好夹；「$\epsilon_2/\mu_2$」→ Y2除以N2；「減」→ 解；「提出來」→ 舉出來；「零」→ 正面／人；「用功」→ 用過；「挑出我的錯誤」→ 挑召我错误；「近似地」→ 禁止地；「投機取巧」→ 投機取少；「設定律」→ 折射定律；「找到」→ 照到；「自洽性」→ 互查性；「入射波」→ 物色波。

> 第四週第一堂。先**更正第 107 集**（電磁學（三）3-1 約 `25:45`–`34:00`）的時間平均：Poynting 向量一個週期平均的最後一個等式漏了 $\frac{1}{2}$；能量密度的時間平均寫錯成帶向量、多一個 $c$ 的式子（純量怎麼會有向量？學生發現了）。再**補充**：單頻均勻平面行波兩分量的相對相位差從哪來？來自**初始條件**——電磁波當初被激發的那個時刻的條件。接著繼續第 109 集：直線偏振的單頻均勻平面行波在兩絕緣介質交界面上的入反折射，先看電場**垂直入射平面（POI）**的情況。三列波的電場都沿 $y$、沒有垂直界面的分量；用 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 得 $B = \sqrt{\epsilon\mu}E$。只用兩個連接條件（$\vec{E}_\parallel$ 連續；界面無自由電流時 $\vec{H}_\parallel$ 連續）就得出
> $$\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{1 - \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}},\qquad \frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}$$
> （化成 $\tan$ 要用折射定律）；兩絕緣介質的磁性相差不遠時令 $\mu_1 = \mu_2$ 可再化簡。複數振幅比原則上藏有相對相位角，但絕緣介質時比值是實數，相對相位角只能是 0 或 180°；真正有意思的是平面波從絕緣介質打到導體。留兩個問題到下節：另外兩個連接條件是否自動成立（自洽檢驗）？為什麼入射波垂直 POI 時，反射波、折射波也跟著垂直 POI（「老天爺說了算」，要證明）？

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正第 107 集的時間平均](#1-更正第-107-集的時間平均)
- [2. 補充：相對相位差從哪來](#2-補充相對相位差從哪來)
- [3. 複習：連接條件、同頻、入射平面](#3-複習連接條件同頻入射平面)
- [4. 電場垂直 POI：設定與磁場](#4-電場垂直-poi設定與磁場)
- [5. 兩條連接條件](#5-兩條連接條件)
- [6. 反射振幅比](#6-反射振幅比)
- [7. 折射振幅比](#7-折射振幅比)
- [8. 留下的兩個問題](#8-留下的兩個問題)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正第 107 集、相對相位的來源 | [▶ 00:00](https://youtu.be/MzGbIAx06R0?t=0) | Eqs. 9.61–9.62（p. 399） |
| 複習連接條件與 POI | [▶ 03:37](https://youtu.be/MzGbIAx06R0?t=217) | Eq. 9.101（p. 408） |
| 電場垂直 POI 的設定 | [▶ 06:45](https://youtu.be/MzGbIAx06R0?t=405) | Prob. 9.17（p. 411） |
| 兩條連接條件 | [▶ 14:59](https://youtu.be/MzGbIAx06R0?t=899) | — |
| 反射振幅比 | [▶ 25:18](https://youtu.be/MzGbIAx06R0?t=1518) | Prob. 9.17 |
| 折射振幅比 | [▶ 32:53](https://youtu.be/MzGbIAx06R0?t=1973) | Prob. 9.17 |
| 留下的問題 | [▶ 44:26](https://youtu.be/MzGbIAx06R0?t=2666) | — |

---

## 1. 更正第 107 集的時間平均

[▶ 00:00](https://youtu.be/MzGbIAx06R0?t=0)

上週第一堂課（電磁學（三）3-1，第 107 集）大約 `25:45` 到影片最後 `34:00` 的兩處錯誤（[▶ 00:00](https://youtu.be/MzGbIAx06R0?t=0)–[▶ 01:00](https://youtu.be/MzGbIAx06R0?t=60)）：

1. **Poynting 向量一個週期的時間平均**：前面的等號都有寫 $\frac{1}{2}$，偏偏最後一個等式忘了寫 $\frac{1}{2}$。
2. **能量密度一個週期的時間平均**：寫成的式子明顯錯了——有學生發現：純量怎麼會有一個向量？而且多出一個 $c$。

> 以下**不是逐字稿內容**，是依 Griffiths Eqs. 9.61–9.62（p. 399）推論的正確式子（板書結果字幕未念出；第 106 集 §6 已列）：真空中沿 $\hat{k}$ 傳播、振幅 $E_0$ 的單頻平面波，
> $$
> \left\langle\vec{S}\right\rangle = \frac{1}{2}c\epsilon_0E_0^2\,\hat{k},\qquad \left\langle u_{EM}\right\rangle = \frac{1}{2}\epsilon_0E_0^2,\qquad \left\langle\vec{S}\right\rangle = c\left\langle u_{EM}\right\rangle\hat{k}
> $$
> 講者最後問「大家想想看這是什麼」，指的應是 $\left\langle u_{EM}\right\rangle$ 乘上 $c\hat{k}$ 就是 $\left\langle\vec{S}\right\rangle$。

---

## 2. 補充：相對相位差從哪來

[▶ 01:00](https://youtu.be/MzGbIAx06R0?t=60)

複習（[▶ 01:00](https://youtu.be/MzGbIAx06R0?t=60)–[▶ 02:33](https://youtu.be/MzGbIAx06R0?t=153)）：上週強調，即便是單頻均勻平面行波也還不很簡單——它是橫波，剩兩個分量，兩分量間可以有相對相位差，造成直線、橢圓或圓偏振，橢圓、圓還分左旋、右旋（第 108 集）。真正簡單的是取其中一個分量：直線偏振的單頻均勻平面電磁行波。

【口頭】**自問自答**（[▶ 02:33](https://youtu.be/MzGbIAx06R0?t=153)、[▶ 03:06](https://youtu.be/MzGbIAx06R0?t=186)）：「一直沒有人要問，那我就自問自答了。」兩個分量之間的相對相位差是怎麼來的？答案是來自**初始條件**——這個電磁波當初被激發出來的那個時刻的條件造成的。

---

## 3. 複習：連接條件、同頻、入射平面

[▶ 03:37](https://youtu.be/MzGbIAx06R0?t=217)

**本題**（[▶ 03:37](https://youtu.be/MzGbIAx06R0?t=217)）：直線偏振的單頻均勻平面電磁行波，在兩個**絕緣介質**交界面上的入射、反射、折射。講完後才講絕緣與導電介質交界面的入反折射。

**複習上週（第 109 集）**（[▶ 04:07](https://youtu.be/MzGbIAx06R0?t=247)–[▶ 05:42](https://youtu.be/MzGbIAx06R0?t=342)）：

- 界面上的連接條件一共四個，各來自一條 Maxwell 方程的積分形式，「所以地位非常尊貴，不能小看」。
- 連接條件必須在**任意時刻**成立 ⇒ 入、反、折射的頻率相等：電磁波反射、折射後頻率不變，也就是顏色不變。
- 連接條件在界面上**任意一點**都要成立 ⇒ 入、反、折射在同一個平面中發生，叫**入射平面**（plane of incidence，POI）。以後畫圖總是把 POI 選成黑板這個平面。
- 電磁理論是線性的，任何單頻均勻平面行波一定可以拆成兩個直線偏振波的線性組合，所以可以不失一般性地只討論直線偏振的單頻均勻平面行波。

**兩種直線偏振**（[▶ 05:42](https://youtu.be/MzGbIAx06R0?t=342)–[▶ 06:45](https://youtu.be/MzGbIAx06R0?t=405)）：橫波剩兩個獨立分量，所以有兩個方向互相垂直的直線偏振，都垂直於波向量 $\vec{k}$。在垂直於 $\vec{k}$ 的平面裡，一個偏振方向**垂直 POI**，另一個**平行 POI**（電場平躺在 POI 裡）。先看垂直 POI 的情況（上週第三堂已開始一點）。

---

## 4. 電場垂直 POI：設定與磁場

[▶ 06:45](https://youtu.be/MzGbIAx06R0?t=405)

**座標**（[▶ 07:16](https://youtu.be/MzGbIAx06R0?t=436)–[▶ 08:16](https://youtu.be/MzGbIAx06R0?t=496)）：黑板平面取成 POI，界面和黑板垂直；下方絕緣介質 1、上方絕緣介質 2。有興趣的界面點通常選為原點（也可以選別處）。$z$ 軸垂直界面、從介質 1 指向介質 2；$x$ 軸沿界面在黑板上，POI 就是 $xz$ 平面；$y$ 軸垂直黑板、**指進去**。

**角度**（[▶ 08:16](https://youtu.be/MzGbIAx06R0?t=496)、[▶ 08:49](https://youtu.be/MzGbIAx06R0?t=529)）：上週推出反射定律，反射角 $\theta_1' = \theta_1$，撇號拿掉；入射角 $\theta_1$ 與折射角 $\theta_2$ 滿足司乃耳定律。圖上折射角畫得比較大，是從**密介質向疏介質**折射的情況。

**電場**（[▶ 08:49](https://youtu.be/MzGbIAx06R0?t=529)–[▶ 10:52](https://youtu.be/MzGbIAx06R0?t=652)）：用複數表示法。不管什麼偏振，橫波的電場都要在垂直於 $\vec{k}$ 的平面裡；現在又要垂直於 POI，那當然就是 $y$ 方向（選指進去為正；若實際指出來，分量就是負實數）。（$e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}$ 偷懶不寫。）

$$
\vec{E}_{\text{入}} = E_{\text{入}0}\vec{e}_y,\qquad \vec{E}_{\text{反}} = E_{\text{反}0}\vec{e}_y,\qquad \vec{E}_{\text{折}} = E_{\text{折}0}\vec{e}_y
$$

注意：這個情況裡入、反、折射的 $\vec{E}$ 都和界面（$xy$ 平面）平行，**沒有 $z$ 分量**。

**更要注意的問題**（[▶ 10:52](https://youtu.be/MzGbIAx06R0?t=652)–[▶ 11:53](https://youtu.be/MzGbIAx06R0?t=713)）：入射波是垂直 POI 的直線偏振波，憑什麼反射、折射的部分也跟著這樣寫？這件事是**需要證明的**——大家先接受，接下來會證明（見 §8）。

**磁場**（[▶ 11:53](https://youtu.be/MzGbIAx06R0?t=713)–[▶ 13:27](https://youtu.be/MzGbIAx06R0?t=807)）：由法拉第定律 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$（第 106 集）：$\vec{k}$、$\vec{E}$、$\vec{B}$ 不只兩兩垂直，按這個順序還要成右手系。以入射波為例，$\vec{E}_{\text{入}}$ 指進去，$\vec{k}\times\vec{E}_{\text{入}}$ 決定 $\vec{B}_{\text{入}}$ 在 POI 裡的方向；反射、折射同理。

**強度比**（[▶ 13:27](https://youtu.be/MzGbIAx06R0?t=807)）：$\vec{k}$ 和 $\vec{E}$ 互相垂直，所以 $B_0 = \frac{k}{\omega}E_0$。入射、反射都在介質 1（$k/\omega = \sqrt{\epsilon_1\mu_1}$），折射在介質 2（$\sqrt{\epsilon_2\mu_2}$）：

$$
B_{\text{入}0} = \sqrt{\epsilon_1\mu_1}E_{\text{入}0},\qquad B_{\text{反}0} = \sqrt{\epsilon_1\mu_1}E_{\text{反}0},\qquad B_{\text{折}0} = \sqrt{\epsilon_2\mu_2}E_{\text{折}0}
$$

【口頭】**絕緣介質的 $\epsilon$ 是正實數嗎？**（[▶ 13:59](https://youtu.be/MzGbIAx06R0?t=839)、[▶ 14:29](https://youtu.be/MzGbIAx06R0?t=869)）：現在講絕緣介質，$\epsilon_1$、$\epsilon_2$ 都大於零；到了導體，$\epsilon$ 會有虛部（另外再說）。偷偷先講：嚴格來講，將來會發現即使絕緣介質的 $\epsilon$ 也有虛部，只是數值很小、忽略，近似成正實數（將來會講為什麼）。

---

## 5. 兩條連接條件

[▶ 14:59](https://youtu.be/MzGbIAx06R0?t=899)

**第一個連接條件**（[▶ 14:59](https://youtu.be/MzGbIAx06R0?t=899)–[▶ 17:06](https://youtu.be/MzGbIAx06R0?t=1026)）：來自法拉第定律的積分形式巧妙地用在界面上——電場平行界面的分量在界面任一點都要連續：

$$
\vec{E}_{1\parallel}\big|_{\text{界面}} = \vec{E}_{2\parallel}\big|_{\text{界面}}
$$

三列波都只有 $y$ 分量（$x$ 分量是零，對但很無聊），只看 $y$ 分量，界面條件是 $z = 0$。

- 三個 $\omega$ 一樣（前面論證過），時變因子 $e^{-i\omega t}$ 消掉；
- 剩下 $e^{i\vec{k}\cdot\vec{r}}$、$e^{i\vec{k}'\cdot\vec{r}}$、$e^{i\vec{k}''\cdot\vec{r}}$：前面論證過共平面，依座標選取三者 $y$ 分量都是零、$x$ 分量相等，所以這三個因子在界面上一樣，也消掉。

$$
E_{\text{入}0} + E_{\text{反}0} = E_{\text{折}0}\qquad\text{（第一式）}
$$

（上週第三堂、教學影片 3-3 已得出，稱為第一式。）

**第二個連接條件**（[▶ 17:06](https://youtu.be/MzGbIAx06R0?t=1026)–[▶ 18:36](https://youtu.be/MzGbIAx06R0?t=1116)）：來自安培定律的積分形式巧妙地用在界面上，本來是 $\left(\vec{H}_{1\parallel} - \vec{H}_{2\parallel}\right)\big|_{\text{界面}} = \vec{K}_f\times\vec{e}_z$（第 092 集）。講直線偏振單頻均勻平面行波的入反折射時，一概考慮**最簡單的情況：界面上既沒有傳導面電流，也沒有自由面電荷**。所以 $\vec{H}$ 平行界面的分量在界面上也連續。$\vec{H}$ 在 POI 裡，沒有 $y$ 分量，有 $x$、$z$ 分量，其中 $x$ 分量平行界面：

$$
H_{\text{入}0}\cos\theta_1 - H_{\text{反}0}\cos\theta_1 = H_{\text{折}0}\cos\theta_2\qquad\text{（第二式）}
$$

**化成電場**（[▶ 18:36](https://youtu.be/MzGbIAx06R0?t=1116)–[▶ 20:07](https://youtu.be/MzGbIAx06R0?t=1207)）：第二式還不能立刻用，要把 $H$ 先換成 $B$、再換成 $E$：$H = \frac{B}{\mu} = \frac{\sqrt{\epsilon\mu}}{\mu}E = \sqrt{\frac{\epsilon}{\mu}}E$，

$$
\sqrt{\frac{\epsilon_1}{\mu_1}}\left(E_{\text{入}0} - E_{\text{反}0}\right)\cos\theta_1 = \sqrt{\frac{\epsilon_2}{\mu_2}}E_{\text{折}0}\cos\theta_2
$$

再用第一式把 $E_{\text{折}0}$ 換成 $E_{\text{入}0} + E_{\text{反}0}$，就退化為只含 $E_{\text{入}0}$、$E_{\text{反}0}$ 的式子——上週第三堂講到這裡。

**振幅比的意義**（[▶ 20:07](https://youtu.be/MzGbIAx06R0?t=1207)–[▶ 21:11](https://youtu.be/MzGbIAx06R0?t=1271)）：要的是反射振幅比入射振幅、折射振幅比入射振幅。仍採複數表示法，所以振幅比裡**隱藏有相對相位角的資訊**（如果有的話），很重要。得到振幅比後，還可以檢查反射、折射的能量，檢查能量守恆。

**背景知識**（[▶ 21:43](https://youtu.be/MzGbIAx06R0?t=1303)–[▶ 22:48](https://youtu.be/MzGbIAx06R0?t=1368)）：電磁理論是線性的，數學上又有傅立葉定理幫忙；所以研究電磁波可以從單頻、單頻平面、單頻均勻平面，一直到真正最簡單的「直線偏振的單頻均勻平面電磁行波」，仍然沒有失去一般性。

---

## 6. 反射振幅比

[▶ 25:18](https://youtu.be/MzGbIAx06R0?t=1518)

（`22:48`–`25:18` 字幕全是幻覺，講者在寫下一塊黑板。）

**Step 1：解比值**（[▶ 25:18](https://youtu.be/MzGbIAx06R0?t=1518)）：$E_{\text{入}0}$ 的部分歸到一側、$E_{\text{反}0}$ 歸到另一側，「沒什麼了不起」：

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1 - \sqrt{\frac{\epsilon_2}{\mu_2}}\cos\theta_2}{\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1 + \sqrt{\frac{\epsilon_2}{\mu_2}}\cos\theta_2}
$$

**相對相位角**（[▶ 25:51](https://youtu.be/MzGbIAx06R0?t=1551)、[▶ 26:21](https://youtu.be/MzGbIAx06R0?t=1581)）：再次強調複數表示法下比值隱含相對相位角。但介質 1、2 都是絕緣介質，開根號裡沒有任何奇怪的東西，都是正實的；所以如果真有相對相位角，情況比較無聊——要麼 0，要麼 180°（$e^{i\pi} = -1$，多一個負號而已）。真正有意思的是平面電磁波從絕緣介質打到導體。

**Step 2：分子分母同除**（[▶ 26:53](https://youtu.be/MzGbIAx06R0?t=1613)–[▶ 30:44](https://youtu.be/MzGbIAx06R0?t=1844)）：想辦法讓分子、分母的第一項變成 1（字幕在 `27:26`–`29:39` 幾乎都是幻覺，以下依講者念出的起點與終點補上中間步驟）。

> 以下**不是逐字稿內容**，是依講者所說「除掉讓它變成 1」「這一步用到折射定律」推論的中間步驟：分子分母同除以 $\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1$，
> $$
> \frac{\sqrt{\epsilon_2/\mu_2}\cos\theta_2}{\sqrt{\epsilon_1/\mu_1}\cos\theta_1} = \frac{\mu_1}{\mu_2}\cdot\frac{\sqrt{\epsilon_2\mu_2}\cos\theta_2}{\sqrt{\epsilon_1\mu_1}\cos\theta_1} = \frac{\mu_1}{\mu_2}\cdot\frac{n_2\cos\theta_2}{n_1\cos\theta_1}
> $$
> 用折射定律 $\frac{n_2}{n_1} = \frac{\sin\theta_1}{\sin\theta_2}$，就變成 $\frac{\mu_1}{\mu_2}\frac{\sin\theta_1\cos\theta_2}{\sin\theta_2\cos\theta_1} = \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}$。

【口頭】**$\tan$ 怎麼跑出來的？**（[▶ 29:39](https://youtu.be/MzGbIAx06R0?t=1779)、[▶ 30:11](https://youtu.be/MzGbIAx06R0?t=1811)）：$\tan = \sin/\cos$，可是原式只有 $\cos$、沒有 $\sin$——所以要小心，這一步顯然用到了**折射定律**（$n = c\sqrt{\epsilon\mu}$，$n_1\sin\theta_1 = n_2\sin\theta_2$）。

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{1 - \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}
$$

**Step 3：$\mu_1 \approx \mu_2$**（[▶ 30:44](https://youtu.be/MzGbIAx06R0?t=1844)–[▶ 32:21](https://youtu.be/MzGbIAx06R0?t=1941)）：假設兩絕緣介質的磁性相差不遠，$\mu_1 \approx \mu_2$（一般來講成立），$\frac{\mu_1}{\mu_2} = 1$，再用 $\tan$ 的和角公式（回去試試看）：

$$
\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{\tan\theta_2 - \tan\theta_1}{\tan\theta_2 + \tan\theta_1} = -\frac{\sin\left(\theta_1 - \theta_2\right)}{\sin\left(\theta_1 + \theta_2\right)}\qquad\left(\mu_1 = \mu_2\right)
$$

（最右式依和角公式推論：分子分母同乘 $\cos\theta_1\cos\theta_2$。）

**用哪一個？**（[▶ 32:21](https://youtu.be/MzGbIAx06R0?t=1941)）：一般用 $\frac{\mu_1}{\mu_2}$ 那個式子；不確定 $\mu_1 = \mu_2$ 就停在那裡，只有確定 $\mu_1$、$\mu_2$ 非常接近時才讓它們相等。

> 以下**不是逐字稿內容**，是依上式推論的相位判讀（$\mu_1 = \mu_2$）：$\frac{E_{\text{反}0}}{E_{\text{入}0}}$ 的正負號就是 $\sin\left(\theta_2 - \theta_1\right)$ 的正負號。從密介質到疏介質（$n_1 > n_2$，$\theta_2 > \theta_1$，講者畫的情況）比值為正，反射波與入射波同相；從疏介質到密介質（$\theta_2 < \theta_1$）比值為負，反射波有 180° 的相位跳變。

---

## 7. 折射振幅比

[▶ 32:53](https://youtu.be/MzGbIAx06R0?t=1973)

**Step 1：代回第一式**（[▶ 34:27](https://youtu.be/MzGbIAx06R0?t=2067)–[▶ 39:18](https://youtu.be/MzGbIAx06R0?t=2358)）：$E_{\text{反}0} = \left(\frac{E_{\text{反}0}}{E_{\text{入}0}}\right)E_{\text{入}0}$ 代進含 $E_{\text{入}0} - E_{\text{反}0}$ 的式子，提出共同因子 $E_{\text{入}0}$，相減很容易算：

$$
\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1}{\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1 + \sqrt{\frac{\epsilon_2}{\mu_2}}\cos\theta_2}
$$

【口頭】過程中講者兩次寫錯（括號裡應是「根號 cos 減根號 cos」、「$E_{\text{入}0} - E_{\text{反}0}$ 是減號」），都由學生當場指出、立刻更正。「這真的是年紀一年比一年大，我犯錯的機率越來越高；不過還好學生還算用功」，挑出錯誤可以加分（[▶ 35:51](https://youtu.be/MzGbIAx06R0?t=2151)–[▶ 40:18](https://youtu.be/MzGbIAx06R0?t=2418)）。

同樣，複數比值仍隱藏相對相位角的資訊；但都是絕緣介質，相對相位角不是 0 就是 180°（[▶ 39:18](https://youtu.be/MzGbIAx06R0?t=2358)、[▶ 39:48](https://youtu.be/MzGbIAx06R0?t=2388)）。

> 以下**不是逐字稿內容**，是推論的檢查：上式等於 $1 + \frac{E_{\text{反}0}}{E_{\text{入}0}}$，符合第一式。分子為正、分母為正，所以絕緣介質之間折射波永遠和入射波同相。

**Step 2：同樣化簡**（[▶ 40:54](https://youtu.be/MzGbIAx06R0?t=2454)–[▶ 43:25](https://youtu.be/MzGbIAx06R0?t=2605)）：分子分母都除以共同因子 $\sqrt{\frac{\epsilon_1}{\mu_1}}\cos\theta_1$，分子剩 2、分母第一項變 1；再用折射定律把 $\frac{\sin\theta_1}{\sin\theta_2}$ 帶進來化成 $\tan$：

$$
\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}
\;\xrightarrow{\ \mu_1 = \mu_2\ }\;
\frac{2\tan\theta_2}{\tan\theta_1 + \tan\theta_2} = \frac{2\sin\theta_2\cos\theta_1}{\sin\left(\theta_1 + \theta_2\right)}
$$

（最右式為推論。）怎麼從一般式化到 $\mu_1 = \mu_2$ 的式子？講者建議「投機取巧」的驗證法：在 $\mu_1 = \mu_2$ 下從結果驗證回去（[▶ 43:25](https://youtu.be/MzGbIAx06R0?t=2605)）。

【課本補充】Griffiths §9.3.3 詳細推導的是電場**平行**入射面的情況（Eqs. 9.101–9.110），並說另外兩條 Fresnel 方程（電場垂直入射面）留給 Prob. 9.17（p. 411）。課本記號 $\alpha \equiv \frac{\cos\theta_T}{\cos\theta_I}$、$\beta \equiv \frac{\mu_1n_2}{\mu_2n_1}$（Eqs. 9.106、9.108），用它寫，本集結果就是 $\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{1 - \alpha\beta}{1 + \alpha\beta}$、$\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2}{1 + \alpha\beta}$（推論；$\alpha\beta = \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}$）。

---

## 8. 留下的兩個問題

[▶ 44:26](https://youtu.be/MzGbIAx06R0?t=2666)

得到振幅比後，接下來看**穿透係數**與**反射係數**就容易了，不在話下（[▶ 44:26](https://youtu.be/MzGbIAx06R0?t=2666)）。另外要探討兩個問題（[▶ 44:26](https://youtu.be/MzGbIAx06R0?t=2666)–[▶ 46:30](https://youtu.be/MzGbIAx06R0?t=2790)）：

1. **自洽性檢驗**：只用了兩個連接條件就得到兩個振幅比，還有兩個沒用到。界面連接條件地位十分尊貴、一定要成立——這個結果和那兩個沒用到的連接條件會不會矛盾？它們應該仍然成立，但是嗎？要檢查，是很重要的自洽性檢驗，待會做。
2. **為什麼反射、折射也垂直 POI？**（上個黑板寫的問題）只看垂直 POI 的入射直線偏振時，為什麼反射波、折射波也跟著是垂直 POI 的直線偏振？「這個不是我說了算，這個是老天爺說了算」，要證明——下節課證明。

「下課休息十分鐘。」

---

## 9. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 第 107 集更正 | $\left\langle\vec{S}\right\rangle = \frac{1}{2}c\epsilon_0E_0^2\hat{k}$，$\left\langle u\right\rangle = \frac{1}{2}\epsilon_0E_0^2$ | $\left\langle\cos^2\right\rangle = \frac{1}{2}$ |
| 相對相位的來源 | 初始條件 | 激發時刻的條件 |
| 設定 | $\vec{E}$ 全沿 $\vec{e}_y$（垂直 POI），無 $z$ 分量 | 反、折射也垂直 POI（待證） |
| $B$ 與 $E$ | $B = \sqrt{\epsilon\mu}E$，$H = \sqrt{\epsilon/\mu}\,E$ | $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ |
| 第一式 | $E_{\text{入}0} + E_{\text{反}0} = E_{\text{折}0}$ | $\vec{E}_\parallel$ 連續 |
| 第二式 | $\sqrt{\frac{\epsilon_1}{\mu_1}}\left(E_{\text{入}0} - E_{\text{反}0}\right)\cos\theta_1 = \sqrt{\frac{\epsilon_2}{\mu_2}}E_{\text{折}0}\cos\theta_2$ | $\vec{H}_\parallel$ 連續（$\vec{K}_f = \vec{0}$） |
| 反射振幅比 | $\frac{1 - \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}$；$\mu_1 = \mu_2$：$-\frac{\sin\left(\theta_1 - \theta_2\right)}{\sin\left(\theta_1 + \theta_2\right)}$ | 折射定律化出 $\tan$ |
| 折射振幅比 | $\frac{2}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}$；$\mu_1 = \mu_2$：$\frac{2\sin\theta_2\cos\theta_1}{\sin\left(\theta_1 + \theta_2\right)}$ | $= 1 + E_{\text{反}0}/E_{\text{入}0}$ |
| 相對相位角 | 絕緣介質：0 或 180° | 比值為實數 |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 另外兩個連接條件的自洽檢驗 | 第 111 集 |
| 為什麼反射、折射也垂直 POI | 第 111 集 |
| 電場平行 POI 的情況、穿透與反射係數、能量守恆 | 第 111 集之後 |
| 絕緣介質打到導體（複數 $\epsilon$、有意思的相位角） | 之後的導體交界面 |

---

## 附：本集一句話總結

> **電場垂直入射平面時，三列波的電場都平行界面，只用 $\vec{E}_\parallel$ 與 $\vec{H}_\parallel$ 連續兩條連接條件就解出 $\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{1 - \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}$、$\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2}{1 + \frac{\mu_1}{\mu_2}\frac{\tan\theta_1}{\tan\theta_2}}$；絕緣介質之間的振幅比是實數，相對相位角只能是 0 或 180°。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」4-1 錄影逐字稿（whisper large-v3-turbo，47:14）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.3.3 整理。*

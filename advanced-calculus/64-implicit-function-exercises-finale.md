---
course: 高等微積分（臺大數學系，101 學年度）
episode: 64
lecture: 單元 64
date: 待補
video: https://youtu.be/E-6nbT6VsUg
notes: 講義 `62_講義_隱函數定理(2).pdf`（習題十五）第 6 題（z³+(x²+y²)z+f=0）、第 10 題（min max 隨參數變動）；`64_講義_隱函數定理的應用.pdf`（後語，含結尾歌詞）
---

# 第 64 集 · 單元 64：習題十五檢討、Cardano 公式、課程結語 [▶ 影片](https://youtu.be/E-6nbT6VsUg)

← 上一集：[63](63-implicit-function-applications.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：—（本課程最後一集）

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 64 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:36:03，whisper large-v3-turbo）＋ 講義 `62_講義_隱函數定理(2).pdf`（習題十五）、`64_講義_隱函數定理的應用.pdf`（後語）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「隱函數定理」聽成「隱藍素／隱瞞書／隱難處／隱藍樹」，「鄰域」聽成「毛鈴／离率」，「$C^\infty$」聽成「C無線／C immediate／C infinite」，「Cardano」聽成「卡達諾／卡丹諾／Katano／卡達納」，「Tartaglia」聽成「Tactalia／塔塔利亞」，「擂台賽」聽成「雷台賽」，「口吃」聽成「口籍／口急／口疾」，「三次方程式」聽成「三字方程式／山豬方生／神之方針」，「虛數」聽成「虛樹」，「複數」聽成「復數」，「判別式」聽成「判別是」，「$\alpha,\beta$」聽成「阿華／R化／Beta」，「$\omega$」照用，「習題」聽成「C題／集體／席地」，「天際線」照用，「鞍點」聽成「暗點／安典」，「Hessian」聽成「黑旋／黑群／黑讯／黑心」，「Jacobian」聽成「角角片」，「domain」聽成「丹麥」，「surface」聽成「sample／Service」，「切平面水平」聽成「切平面垂平」，「偏導數」聽成「片老數／篇老數」，「洗禮」聽成「洗念」，「大江蜿蜒曲折」聽成「大疆婉言曲折」，「厚德載物」聽成「厚德在物」，「川流不息」聽成「川流不洗」，「圓柏」聽成「圓泊」。開頭 [00:00] 的「曲名…李宗盛」、「谢谢观看」「中文字幕提供」「请不吝点赞…」「字幕志愿者」、[36:43] 雜字是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 習題 6：z³+(x²+y²)z+f(x,y)=0](#1-習題-6zxyzfxy0)
- [2. 【口頭】三次方程式的故事](#2-口頭三次方程式的故事)
- [3. Cardano 公式](#3-cardano-公式)
- [4. 回到習題 6：f(0,0)=0 時](#4-回到習題-6f000-時)
- [5. 習題 10：min max 隨參數變動](#5-習題-10min-max-隨參數變動)
- [6. 習題 10 的分析推導：鞍點](#6-習題-10-的分析推導鞍點)
- [7. 【口頭】課程結語](#7-口頭課程結語)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與前面集數的連結](#9-與前面集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 習題 6(a) | [▶ 00:00](https://youtu.be/E-6nbT6VsUg?t=0) | 習題十五 #6 |
| 三次方程式歷史 | [▶ 07:15](https://youtu.be/E-6nbT6VsUg?t=435) | — |
| Cardano 公式 | [▶ 14:15](https://youtu.be/E-6nbT6VsUg?t=855) | — |
| 習題 6(b) | [▶ 21:40](https://youtu.be/E-6nbT6VsUg?t=1300) | 習題十五 #6 |
| 習題 10 | [▶ 36:43](https://youtu.be/E-6nbT6VsUg?t=2203) | 習題十五 #10 |
| 分析推導 | [▶ 1:01:24](https://youtu.be/E-6nbT6VsUg?t=3684) | — |
| 結語 | [▶ 1:25:26](https://youtu.be/E-6nbT6VsUg?t=5126) | 後語 |

---

## 1. 習題 6：z³+(x²+y²)z+f(x,y)=0

[▶ 00:00](https://youtu.be/E-6nbT6VsUg?t=0)

**題目**（習題十五 #6）：$\varphi(x,y,z)=z^3+(x^2+y^2)z+f(x,y)=0$，$f\in C^\infty(\mathbb R^2)$，$f(0,0)\ne0$。在 $(0,0)$ 附近能否寫成 $z=z(x,y)$？可微性如何？$f(0,0)\ne0$ 這條件能不能拿掉？

**(a) $f(0,0)\ne0$**：【口頭】這部分大概沒有問題。 [▶ 00:00](https://youtu.be/E-6nbT6VsUg?t=0)

1. $\varphi_z=3z^2+x^2+y^2$，$\varphi_z(0,0,z_0)=3z_0^2$。 [▶ 01:13](https://youtu.be/E-6nbT6VsUg?t=73)
2. 在 $(0,0)$：$z_0^3=-f(0,0)\ne0$ ⇒ $z_0\ne0$ ⇒ $\varphi_z\ne0$。 [▶ 01:44](https://youtu.be/E-6nbT6VsUg?t=104)
3. 隱函數定理：存在 $B_\delta(0,0)$，$z=z(x,y)$，$\varphi(x,y,z(x,y))=0$。 [▶ 02:14](https://youtu.be/E-6nbT6VsUg?t=134)
4. $f\in C^\infty$ ⇒ $\varphi\in C^\infty$ ⇒ $z\in C^\infty$，無窮可導。 [▶ 03:52](https://youtu.be/E-6nbT6VsUg?t=232)

**(b) $f(0,0)=0$**：$z(0,0)=0$，$\varphi_z(0,0,0)=0$——隱函數定理失敗，沒辦法用它判斷。好在這是三次式，可以用 Cardano 公式直接解。 [▶ 04:29](https://youtu.be/E-6nbT6VsUg?t=269)

---

## 2. 【口頭】三次方程式的故事

[▶ 07:15](https://youtu.be/E-6nbT6VsUg?t=435)

【口頭】二次方程式配方大家都會，三次方程式的公式一直找不出來。當時義大利流行數學擂台賽，雙方互出題目比誰先解出。大約 1530 年，Tartaglia（意思是「口吃者」）小時候在義法戰爭中被法國軍人砍傷下巴，從此講話口吃；但他很聰明，已經差不多找到三次方程式的解法。有一次和一位大學教授比賽，各出三十題，他兩天內全部解出，結果三十比零，震驚義大利北部。 [▶ 08:58](https://youtu.be/E-6nbT6VsUg?t=538)

【口頭】[▶ 10:32](https://youtu.be/E-6nbT6VsUg?t=632) Cardano 很好奇，跟了 Tartaglia 好幾個月，請他喝酒吃飯；Tartaglia 在一次喝酒時告訴他解法，要他保證不告訴任何人、發表前要經他同意。大約 1545 年 Cardano 把解法公布，所以現在叫 Cardano 公式；Cardano 認為他公布的不是 Tartaglia 的結果，而是另一個人（字幕作「Pharaoh」）的。老師說其實當時大家都在想這個問題，不會只有一個人會。 [▶ 12:06](https://youtu.be/E-6nbT6VsUg?t=726)

【口頭】[▶ 12:38](https://youtu.be/E-6nbT6VsUg?t=758) 三次方程式的解很重要的一點是引進了虛數：解的過程會跑出大家從來不認識的東西，就叫虛數；後來 Bombelli（字幕作「Bombieri」）整理，才有今天的複數。這是數學發展很重要的一章。

【口頭】[▶ 13:44](https://youtu.be/E-6nbT6VsUg?t=824) 老師附帶一句：如果某件事不想讓別人知道，就不要告訴任何人，連最親密的人也不要講——繞一圈，第 $N$ 個人還是會聽到。

> ⚠️ 待確認：字幕「Pharaoh」所指的人名無法從逐字稿確認（依上下文應是比 Tartaglia 更早得到解法的數學家）。

---

## 3. Cardano 公式

[▶ 06:04](https://youtu.be/E-6nbT6VsUg?t=364)

**化簡** [▶ 06:42](https://youtu.be/E-6nbT6VsUg?t=402)：$x^3+ax^2+bx+c=0$，令 $u=x-\frac a3$（字幕如此；應為 $x=u-\frac a3$）可消去二次項，所以只要解
$$
x^3+px+q=0 .
$$

**解法** [▶ 14:15](https://youtu.be/E-6nbT6VsUg?t=855)：令 $x=u+v$（$u,v$ 待定），
$$
x^3=u^3+v^3+3uv(u+v),
$$
代入得
$$
u^3+v^3+q+(3uv+p)(u+v)=0 .
$$
取 $u^3+v^3=-q$、$uv=-\frac p3$。 [▶ 15:55](https://youtu.be/E-6nbT6VsUg?t=955) 則 $u^3+v^3=-q$、$u^3v^3=-\left(\frac p3\right)^3$，$u^3,v^3$ 是二次方程式
$$
t^2+qt-\left(\frac p3\right)^3=0
$$
的兩根： [▶ 17:29](https://youtu.be/E-6nbT6VsUg?t=1049)
$$
t=-\frac q2\pm\sqrt D,\qquad D=\left(\frac q2\right)^2+\left(\frac p3\right)^3\ \text{（判別式）}.
$$
令 $\alpha=-\frac q2+\sqrt D$、$\beta=-\frac q2-\sqrt D$，$u^3=\alpha$、$v^3=\beta$。 [▶ 19:02](https://youtu.be/E-6nbT6VsUg?t=1142)

$u$ 有三個值 $\alpha^{1/3},\alpha^{1/3}\omega,\alpha^{1/3}\omega^2$（$\omega$ 是 1 的立方根），$v$ 同理；因 $uv=-\frac p3$ 是實數，要配對： [▶ 20:09](https://youtu.be/E-6nbT6VsUg?t=1209)
$$
x=\alpha^{1/3}+\beta^{1/3},\quad\alpha^{1/3}\omega+\beta^{1/3}\omega^2,\quad\alpha^{1/3}\omega^2+\beta^{1/3}\omega .
$$
- $D>0$：一實根、兩虛根。
- $D<0$：三實根。 [▶ 21:10](https://youtu.be/E-6nbT6VsUg?t=1270)

> ⚠️ 逐字稿缺字：[▶ 16:28](https://youtu.be/E-6nbT6VsUg?t=988)–[▶ 17:29](https://youtu.be/E-6nbT6VsUg?t=1049) 字幕的 $p,q$ 位置和二次方程式的符號混亂（「T 平方減掉 Qt」），老師自己也問「$P$ 跟 $Q$ 會不會寫錯」；[▶ 23:22](https://youtu.be/E-6nbT6VsUg?t=1402)–[▶ 26:04](https://youtu.be/E-6nbT6VsUg?t=1564) 學生提醒 $u^3=\alpha$、$u=\alpha^{1/3}$ 的寫法，老師更正。上面依代數整理。

---

## 4. 回到習題 6：f(0,0)=0 時

[▶ 21:40](https://youtu.be/E-6nbT6VsUg?t=1300)

$z^3+(x^2+y^2)z+f(x,y)=0$：$p=x^2+y^2$，$q=f(x,y)$， [▶ 22:20](https://youtu.be/E-6nbT6VsUg?t=1340)
$$
D=\left(\frac f2\right)^2+\left(\frac{x^2+y^2}3\right)^3\ge0 .
$$
所以只有一個實根（$D>0$ 時）： [▶ 26:38](https://youtu.be/E-6nbT6VsUg?t=1598)
$$
z(x,y)=\left(-\frac f2+\sqrt D\right)^{1/3}+\left(-\frac f2-\sqrt D\right)^{1/3}.
$$
【口頭】隱函數定理在這裡行不通，但用 Cardano 公式確實可以解出來。 [▶ 27:29](https://youtu.be/E-6nbT6VsUg?t=1649)

**可微性** [▶ 28:01](https://youtu.be/E-6nbT6VsUg?t=1681)：老師先說應該是 $C^\infty$（開根號、開立方好像還是很好的函數）；學生指出求導後分母會出現 0（開立方 $t^{1/3}$ 在 $t=0$ 不可導，$\sqrt D$ 在 $D=0$ 也是）。老師說不太確定，連 $C^1$ 都可能有問題，請同學自己去算；至少 $z$ 在 $(0,0)$ 附近連續沒有問題。 [▶ 32:48](https://youtu.be/E-6nbT6VsUg?t=1968)

> ⚠️ 待確認：$f(0,0)=0$ 時 $z(x,y)$ 在原點是否 $C^1$，課堂沒有結論。以下**不是逐字稿內容**，是依推論的提示：例如 $f\equiv0$ 時 $z\equiv0$（$C^\infty$）；$f(x,y)=x$ 時沿 $y=0$ 有 $z^3+x^2z+x=0$，$z\approx-x^{1/3}$，在原點不可導。所以一般而言 $f(0,0)\ne0$ 這條件不能拿掉（若要可微）。

---

## 5. 習題 10：min max 隨參數變動

[▶ 36:43](https://youtu.be/E-6nbT6VsUg?t=2203)

**題目**（習題十五 #10）：$f(x,y,t)$ 在 $[a,b]\times[c,d]\times(-\delta,\delta)$ 上連續，$t=0$ 時 $\min_y\max_xf(x,y)$ 發生於 $(x_0,y_0)$；$t$ 微小變動時 min max 發生在 $(x(t),y(t))$。$x(t),y(t)$ 是 $t$ 的連續函數嗎？要 $C^1$ 需要什麼條件？

【課堂討論】[▶ 37:31](https://youtu.be/E-6nbT6VsUg?t=2251) 老師問有沒有同學做出來、要不要上台講；學生都說沒有。

**邊界上的點沒有希望** [▶ 38:05](https://youtu.be/E-6nbT6VsUg?t=2285)：一維的圖：$f(x,t)$ 有兩個一樣高的最大值，一個在邊界；$t$ 稍微變，一個下沉、一個上浮，最大值就跳到另一點，miss 掉了。所以邊界上的不考慮。

**天際線** [▶ 40:11](https://youtu.be/E-6nbT6VsUg?t=2411)：站在操場遠觀群山，沿一個方向看過去最高的那一點，連起來是天際線；$\max$ 是天際線，$\min\max$ 是天際線的最低點。

**交叉的坡也不行** [▶ 41:16](https://youtu.be/E-6nbT6VsUg?t=2476)：兩個山坡交叉時，天際線在交點不可微，天際線最低點可能在兩個坡上各有一點；$t$ 一變就跳到另一邊去。內點也可能這樣：前面一個坡、後面一個坡，同一高度有兩個點。 [▶ 42:52](https://youtu.be/E-6nbT6VsUg?t=2572) 所以要假設 min max 點在同一個 surface 上（domain 內部、單一曲面）。 [▶ 45:56](https://youtu.be/E-6nbT6VsUg?t=2756)

**直觀：是鞍點** [▶ 47:06](https://youtu.be/E-6nbT6VsUg?t=2826)：沿「取 max」的方向看，$(x_0,y_0)$ 是最高點，附近比它低；沿天際線（黃線）看，它是最低點，附近比它高 ⇒ $(x_0,y_0)$ 是 $f$ 的**鞍點**。 [▶ 49:26](https://youtu.be/E-6nbT6VsUg?t=2966)

**條件與結論** [▶ 53:06](https://youtu.be/E-6nbT6VsUg?t=3186)：$f\in C^2$，
$$
f_x=f_y=0,\qquad H=\begin{vmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{vmatrix}<0\quad\text{at }(x_0,y_0,0).
$$
1. $H$ 連續 ⇒ 附近 $H<0$，仍是鞍點。 [▶ 57:33](https://youtu.be/E-6nbT6VsUg?t=3453)
2. 解 $f_x(x,y,t)=0$、$f_y(x,y,t)=0$ 的 $x,y$：Jacobian 就是 $H\ne0$。 [▶ 58:38](https://youtu.be/E-6nbT6VsUg?t=3518)
3. 隱函數定理 ⇒ $x=x(t)$、$y=y(t)$，$t\in(-\delta,\delta)$；$f\in C^2$ ⇒ $f_x,f_y\in C^1$（「吃掉一次」）⇒ $x(t),y(t)\in C^1$。 [▶ 59:51](https://youtu.be/E-6nbT6VsUg?t=3591)

【口頭】[▶ 54:42](https://youtu.be/E-6nbT6VsUg?t=3282) 複習：$H>0$ 是極值，$H<0$ 是鞍點，$H=0$ 無法判斷。

---

## 6. 習題 10 的分析推導：鞍點

[▶ 1:01:24](https://youtu.be/E-6nbT6VsUg?t=3684)

【口頭】剛才用圖形看，也可以直接用隱函數定理推。（這裡老師固定 $x$、對 $y$ 取 max，再對 $x$ 取 min；與講義題目 $\min_y\max_x$ 的變數角色對調，不影響結論。）

1. 固定 $x$，$f(x,\cdot,0)$ 在 $y$ 取 max ⇒ $f_y=0$；**要求** $f_{yy}<0$（max 不一定這樣，但要求它）。 [▶ 1:04:13](https://youtu.be/E-6nbT6VsUg?t=3853)
2. $f_{yy}\ne0$ ⇒ 由隱函數定理，$f_y(x,y,0)=0$ 可解出 $y=y(x)$（天際線）。 [▶ 1:05:49](https://youtu.be/E-6nbT6VsUg?t=3949)
3. $F(x)=f(x,y(x))$ 在 $x_0$ 取 min： [▶ 1:11:27](https://youtu.be/E-6nbT6VsUg?t=4287)
$$
F'=f_x+f_yy'=f_x=0\quad(\text{因 }f_y=0).
$$
   所以兩個一階偏導都是 0，切平面水平。 [▶ 1:12:34](https://youtu.be/E-6nbT6VsUg?t=4354)
4. 再導一次（min ⇒ $>0$）： [▶ 1:14:41](https://youtu.be/E-6nbT6VsUg?t=4481)
$$
F''=f_{xx}+2f_{xy}y'+f_{yy}y'^2+f_yy''=f_{xx}+2f_{xy}y'+f_{yy}y'^2>0 .
$$
5. 對 $f_y(x,y(x))=0$ 求導：$f_{yx}+f_{yy}y'=0$ ⇒ $y'=-\frac{f_{xy}}{f_{yy}}$。 [▶ 1:20:00](https://youtu.be/E-6nbT6VsUg?t=4800) 代入：
$$
f_{xx}-\frac{f_{xy}^2}{f_{yy}}>0 .
$$
6. 兩邊乘 $f_{yy}<0$（不等號反向）：$f_{xx}f_{yy}-f_{xy}^2<0$，即 $H<0$——鞍點。 [▶ 1:24:06](https://youtu.be/E-6nbT6VsUg?t=5046)

> ⚠️ 逐字稿缺字：[▶ 1:16:59](https://youtu.be/E-6nbT6VsUg?t=4619) 學生提醒是 $y'^2$ 不是 $y'$；[▶ 1:18:54](https://youtu.be/E-6nbT6VsUg?t=4734) 老師先寫 $<0$，學生提醒對 $x$ 是取 min，改成 $>0$；[▶ 1:24:06](https://youtu.be/E-6nbT6VsUg?t=5046) 學生指出 $y'$ 的式子寫錯（應用 $f_{yx}$），老師「我一直納悶怎麼搞的」，更正後 Hessian 就出來了。

【口頭】[▶ 1:24:37](https://youtu.be/E-6nbT6VsUg?t=5077) 這是純粹從分析的觀點「搞式子」；老師比較喜歡剛才直接用直觀去看。

---

## 7. 【口頭】課程結語

[▶ 1:25:26](https://youtu.be/E-6nbT6VsUg?t=5126)

【口頭】感謝大家這一年的堅持：從 126 位同學到最後還坐在這裡，需要相當的毅力。高等微積分很累，但經過這個洗禮，對數學的想法、深度、廣度都不一樣。 [▶ 1:26:01](https://youtu.be/E-6nbT6VsUg?t=5161)

【口頭】[▶ 1:26:34](https://youtu.be/E-6nbT6VsUg?t=5194) 習題不簡單，做不出來不用太難過；它不是給你一個公式去套，而是訓練數學思想——像剛才這個很實際的問題，怎麼切入、怎麼分析，這是一種能力。希望這一年一直在體悟怎麼看問題、想問題、分析問題。班上很多又聰明又用功的學生，老師看了很開心。 [▶ 1:27:07](https://youtu.be/E-6nbT6VsUg?t=5227)

**送給同學的歌** [▶ 1:31:06](https://youtu.be/E-6nbT6VsUg?t=5466)：老師解說自己寫的歌詞——大江蜿蜒曲折、歷經重山阻隔，到了平原孕育大地、滋潤眾生，有自強不息、川流不息的精神；高山靜默無語、任憑雪封雨淋，絕壁上仍長出孤松，雪水融成小溪、溪邊開滿香花，山林滋生萬物，有「厚德載物」的美德。 [▶ 1:31:36](https://youtu.be/E-6nbT6VsUg?t=5496) 老師說曲譜（朋友幫忙轉成五線譜）找不到，就當場清唱。 [▶ 1:33:15](https://youtu.be/E-6nbT6VsUg?t=5595) 希望同學像大江、像高山，將來能成就學問、照顧人群。 [▶ 1:35:33](https://youtu.be/E-6nbT6VsUg?t=5733)

【講義補充】講義《後語》收錄完整歌詞：

> 大江婉蜒曲折　歷經重山阻隔　瀑下千仞崗　浪捲萬里崖　漁唱夕陽紅　稻舞平野青
> 高山靜默無語　任憑雪封雨淋　寒風出勁柏　絕壁有孤松　花開溪澗香　獸潛山林深

《後語》也回顧整門課的脈絡（由 0 與 1 建整數、有理數、實數，實數完備性推出連續函數性質與微積分基本定理），說明講義刻意不只是定義定理的堆砌，並鼓勵曾被這門課卡住的同學不要喪氣。

---

## 8. 一頁速查表

- **習題 6(a)**：$\varphi_z(0,0,z_0)=3z_0^2$，$z_0^3=-f(0,0)\ne0$ ⇒ 可解且 $C^\infty$。
- **習題 6(b)**：$f(0,0)=0$ ⇒ $\varphi_z=0$，定理失敗；Cardano：$D=\left(\frac f2\right)^2+\left(\frac{x^2+y^2}3\right)^3\ge0$，唯一實根 $z=\left(-\frac f2+\sqrt D\right)^{1/3}+\left(-\frac f2-\sqrt D\right)^{1/3}$，連續；可微性不一定。
- **Cardano 公式**：$x^3+px+q=0$，$x=u+v$，$u^3+v^3=-q$、$uv=-\frac p3$ ⇒ $u^3,v^3=-\frac q2\pm\sqrt{\left(\frac q2\right)^2+\left(\frac p3\right)^3}$。$D>0$ 一實根，$D<0$ 三實根。
- **習題 10**：min max 點要在內部、單一曲面上；它是鞍點：$f_x=f_y=0$、$H<0$。$f\in C^2$ ⇒ 由隱函數定理解 $f_x=f_y=0$（Jacobian $=H\ne0$）得 $(x(t),y(t))\in C^1$。
- **分析推導關鍵**：$F(x)=f(x,y(x))$，$F''=f_{xx}+2f_{xy}y'+f_{yy}y'^2>0$，$y'=-f_{xy}/f_{yy}$ ⇒ $f_{xx}-f_{xy}^2/f_{yy}>0$，乘 $f_{yy}<0$ ⇒ $H<0$。

---

## 9. 與前面集數的連結

| 本集觀念 | 前面在哪裡 |
|---|---|
| 隱函數定理、Jacobian 條件 | 第 62 集 |
| 極小點隨參數平滑變動（Hessian $>0$） | 第 63 集 |
| 二變數極值判別（Hessian 的正負） | [第 41 集](41-derivatives-and-extrema.md)、[第 42 集](42-extrema-lagrange-multipliers.md) |
| 實數完備性 → 微積分基本定理的主線 | 上學期開頭（第 1 集起） |

---

## 附：本集一句話總結

> **最後一堂課檢討習題：$z^3+(x^2+y^2)z+f=0$ 在 $f(0,0)\ne0$ 時用隱函數定理即得 $C^\infty$ 解，$f(0,0)=0$ 時定理失敗但 Cardano 公式仍給出唯一實根（順帶講三次方程式與虛數誕生的故事）；min max 點隨參數變動的問題，關鍵是它是鞍點（$H<0$），於是可用隱函數定理得到 $C^1$ 的 $(x(t),y(t))$。最後老師以「大江、高山」的歌送給修完一年高等微積分的同學。**

---

## ⚠️ 待確認清單

1. [▶ 12:06](https://youtu.be/E-6nbT6VsUg?t=726) 字幕「Pharaoh」所指的數學家人名。
2. [▶ 32:48](https://youtu.be/E-6nbT6VsUg?t=1968) $f(0,0)=0$ 時 $z(x,y)$ 在原點的可微性，課堂沒有結論（筆記附推論的反例）。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 64 錄影逐字稿（whisper large-v3-turbo，1:36:03）與講義 `62_講義_隱函數定理(2).pdf`、`64_講義_隱函數定理的應用.pdf` 整理。*

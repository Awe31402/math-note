---
course: 電磁學（三）（中興大學物理系）
episode: 105
lecture: 電磁學（三）2-2 無源區中的電磁波方程
date: 2021-10-01（YouTube 上傳日）
video: https://youtu.be/UPbMs0fly4U
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.1.2（pp. 387–388，複數表示法與線性疊加）、§9.2.1–§9.2.2（pp. 393–395，無源區波動方程與單頻波）（PDF pp. 406–407, 412–414）
---

# 第 105 集 · 電磁學（三）2-2：無源區中的電磁波方程（波動方程推導與增根警訊、單頻波合理性、複數表示法兩大注意事項、行波與複數空間振幅）[▶ 影片](https://youtu.be/UPbMs0fly4U)

← 上一集：[104（電磁場的動量和動量流（續））](104-em-field-momentum-and-momentum-flux-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[106（無源區中的單頻平面電磁行波）](106-monochromatic-plane-waves-in-source-free-region.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 105 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（28:26，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.1.2、§9.2.1–§9.2.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（與量子物理複數態函數的本質區別、算符不可逆、教學順序說明）
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「無源區」→ 无缘区、「第零階近似」→ 地零阶近似、「橫波／縱波」→ 恒波／中波、「齊次線性」→ 其次线性、「海森堡不確定關係式」→ 海森堡不确定关系式（正確）、「單頻」→ 单品／单凭、「共振腔」→ 共振枪、「複數表示法」→ 复述表示法／负数表示法、「實部／虛部」→ 十步／十不／虚步、「態函數」→ 太函数、「簡諧振子」→ 剪辑证词／减协症子、「行波／駐波」→ 新波／助波、「角頻率」→ 较频率、「攪和在一起」→ 缴获在一起。

---

## 本集概要

1. **無源區波動方程與「增根」警訊**：由四條無源麥克斯韋方程（刻意將兩條動力學旋度方程置前、兩條橫波條件散度方程置後）推導出 $\vec{E}$ 與 $\vec{B}$ 各自的波動方程（共 6 條同型純量方程）。**核心提醒**：解耦過程會引入**增根**——滿足波動方程的 $\vec{E}, \vec{B}$ 未必滿足原麥克斯韋方程，解出後**必須代回橫波條件與兩條旋度方程篩除增根、鎖定電與磁之關聯**。
2. **為何可不失一般性地研究單頻電磁波**：真實世界沒有嚴格單頻波（量子層面受海森堡不確定原理限制，古典亦有諸多因素），但因麥克斯韋方程組是**線性的**，任意真實波皆可寫成不同頻率單頻波的線性疊加（連續頻譜積分），故研究單頻波不失一般性。
3. **複數表示法之兩大注意事項**：（一）古典電磁學用複數純為**圖計算方便**，與量子物理受微觀粒子本質逼迫而必須用複數態函數截然不同；（二）複數法**僅適用於線性運算**（加減、乘實數常數、微積分、偏微），遇非線性運算（如兩場相乘）切忌盲套！自本集一路至共振腔結尾，板書所寫 $\vec{E}, \vec{B}, \vec{D}, \vec{H}$ 均為複數場，物理場須取實部 $\mathrm{Re}\left[\cdot\right]$。
4. **同頻要求與行波的關鍵條件**：由法拉第／安培定律知 $\vec{E}$ 與 $\vec{B}$ 必須具有相同角頻率 $\omega$；且欲得**行波解**（節點隨時間移動），空間振幅 $\vec{E}\left(\vec{r}\right), \vec{B}\left(\vec{r}\right)$ **必須允許取複數值**，否則若僅取實數，取實部後節點位置不隨時間變化，只會得到**駐波解**。

---

## 1. 講課順序與大無源區設定

[▶ 00:00](https://youtu.be/UPbMs0fly4U?t=0)

- **講課順序與邏輯順序顛倒**：邏輯上電磁波必先由時變源產生（電磁輻射），再傳入無源區；因有源區輻射數學複雜，本課程先假設電磁波已被產生，研究其進入廣大**無源區（source-free region）**後的傳播行為，輻射留待學期末討論。
- **第零階近似**：假設無源區非常廣大，第零階近似視為全三維空間皆為無源真空（暫不管遙遠的邊界條件與初始產生條件）。課堂以**真空背景**推導，請學生自行作為習題推廣至**線性、均勻、各向同性的最簡單介質**（$\varepsilon_0 \to \varepsilon,\; \mu_0 \to \mu$）。

---

## 2. 無源區波動方程推導與「增根」警訊

[▶ 02:07](https://youtu.be/UPbMs0fly4U?t=127)

### 2.1 四條無源麥克斯韋方程（刻意調整排序）

將具真正動力學意義的兩條旋度方程置於前方，而作為輔助／初始條件（並負責保證**電磁波是橫波**，對比聲波是縱波）的兩條散度方程置於後方：
1. $\nabla\times\vec{E} + \dfrac{\partial\vec{B}}{\partial t} = \vec{0}$
2. $\nabla\times\vec{B} - \mu_0\varepsilon_0\dfrac{\partial\vec{E}}{\partial t} = \vec{0}$
3. $\nabla\cdot\vec{E} = 0$（橫波條件之一）
4. $\nabla\cdot\vec{B} = 0$（橫波條件之二）

### 2.2 推導波動方程

[▶ 03:12](https://youtu.be/UPbMs0fly4U?t=192) 對第 1 式左右同取旋度，利用向量恆等式 $\nabla\times\left(\nabla\times\vec{E}\right) = \nabla\left(\nabla\cdot\vec{E}\right) - \nabla^2\vec{E}$、偏微分順序對調（物理量行為良好）、第 3 式 $\nabla\cdot\vec{E} = 0$ 與第 2 式 $\nabla\times\vec{B} = \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$：
$$\nabla\left(\underbrace{\nabla\cdot\vec{E}}_{=0}\right) - \nabla^2\vec{E} + \frac{\partial}{\partial t}\left(\nabla\times\vec{B}\right) = \vec{0} \implies \nabla^2\vec{E} - \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2} = \vec{0}$$
同理對第 2 式取旋度並代入第 4 式與第 1 式，得磁場波動方程。合併寫為：
$$\left(\nabla^2 - \mu_0\varepsilon_0\frac{\partial^2}{\partial t^2}\right)\begin{pmatrix}\vec{E}\left(\vec{r}, t\right) \\ \vec{B}\left(\vec{r}, t\right)\end{pmatrix} = \vec{0}$$

- 實質上這是 **6 條數學形式完全相同的純量波動方程**（$\vec{E}, \vec{B}$ 各三個分量），適用於無源區內任意空間點與任意時刻 $t$。
- 【口頭】**齊次線性方程為何有非零解？** [▶ 10:54](https://youtu.be/UPbMs0fly4U?t=654) 複習物理數學（二）：無源波動方程右側為零屬齊次線性方程，其之所以存在非零解，是因為波動算符 $\left(\nabla^2 - \mu_0\varepsilon_0\frac{\partial^2}{\partial t^2}\right)$ 作為線性算符是**不可逆的**。

### 2.3 重大觀念警訊：推導過程存在「增根」！

[▶ 05:48](https://youtu.be/UPbMs0fly4U?t=348)

- 雖然推導上述波動方程的過程中，四條無源麥克斯韋方程全部都用上了，但仔細觀察會發現：**在波動方程中，$\vec{E}$ 與 $\vec{B}$ 已經完全分離解耦，彼此毫無關聯！**
- 這代表從麥克斯韋方程推到波動方程的過程中引入了**增根（extraneous solutions）**——某些滿足波動方程的 $\left(\vec{E}, \vec{B}\right)$ 並不滿足原本的無源麥克斯韋方程（可能違反 $\nabla\cdot\vec{E} = 0, \nabla\cdot\vec{B} = 0$ 橫波條件，或未能滿足法拉第／安培旋度關聯）。
- **嚴格求解流程** [▶ 09:24](https://youtu.be/UPbMs0fly4U?t=564)：我們真正要的是**無源麥克斯韋方程的解**！因此解完波動方程之後工作還沒結束，**必須將解代回**：
  1. 兩條散度方程（橫波條件），刪除不滿足橫波條件的增根；
  2. 兩條旋度方程，確立並鎖定 $\vec{E}$ 與 $\vec{B}$ 之間的定量與方向關聯。

---

## 3. 單頻電磁波與複數表示法的兩大注意事項

### 3.1 為何研究單頻電磁波不失一般性？

[▶ 11:25](https://youtu.be/UPbMs0fly4U?t=685)

- 真實世界中的電磁波沒有嚴格的單頻波（考慮量子效應時，海森堡不確定原理即已保證；即使在純古典觀念下亦有種種原因使頻譜展寬），一般真實電磁波是連續頻率分佈之單頻波的積分疊加。
- 然而麥克斯韋方程組是**線性的**（「老天爺賞一碗飯吃」），線性系統的根本特色就是「全體性質 ＝ 各組成部分性質之疊加」，故專注研究角頻率為 $\omega$ 的**單頻電磁波（monochromatic wave）**毫無失一般性！從本集一路到共振腔結尾，課程皆探討單頻電磁波。

### 3.2 複數表示法（Complex Representation）的兩大注意事項

[▶ 14:00](https://youtu.be/UPbMs0fly4U?t=840)

1. **注意事項一：純粹圖方便，與量子物理本質完全不同** [▶ 14:31](https://youtu.be/UPbMs0fly4U?t=871)：
   - 本課程仍是古典非量子電磁學，使用複數表示法**僅為簡化繁瑣計算、避免出錯**（技術選擇，不用也能做只是非常痛苦）；
   - 量子物理中態函數必須取複數值，則是微觀粒子不確定行為之物理本質所逼，別無選擇，兩者動機截然不同。
2. **注意事項二：僅於「全程線性運算」時合法** [▶ 17:11](https://youtu.be/UPbMs0fly4U?t=1031)：
   - 加減、乘上實數常數、全微分、對時空偏微分（任意階）、積分等均為**線性運算**，滿足「先運算再取實部 ＝ 先取實部再運算」；
   - 因此可先將實數物理場擴充為複數值場，一路執行線性運算，**把取實部 $\mathrm{Re}\left[\cdot\right]$ 留到最後一步**；
   - **警告**：電磁波課程中有少數步驟涉及**非線性運算**（如兩場相乘求能量流、動量流），屆時必須特別小心不可盲目照搬複數乘法！
3. **本課程記號約定（從本集一路至共振腔結束）** [▶ 21:22](https://youtu.be/UPbMs0fly4U?t=1282)：
   - 板書直接書寫的 $\vec{E}, \vec{B}$（及介質中之 $\vec{D}, \vec{H}$）**皆為複數值向量場**，不再另加波浪號；真正可測量的物理場分別為：
     $$\vec{E}_{\text{物理}}\left(\vec{r}, t\right) = \mathrm{Re}\left[\vec{E}\left(\vec{r}, t\right)\right], \qquad \vec{B}_{\text{物理}}\left(\vec{r}, t\right) = \mathrm{Re}\left[\vec{B}\left(\vec{r}, t\right)\right]$$

---

## 4. 單頻同頻要求與「行波必具複數空間振幅」

[▶ 22:25](https://youtu.be/UPbMs0fly4U?t=1345)

單頻複數電磁場寫成空間部分與時間指數因子之乘積（時間指數常採 $e^{-i\omega t}$）：
$$\vec{E}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}\right)e^{-i\omega t}, \qquad \vec{B}\left(\vec{r}, t\right) = \vec{B}\left(\vec{r}\right)e^{-i\omega t}$$

1. **為何 $\vec{E}$ 與 $\vec{B}$ 必須具有相同的角頻率 $\omega$？** [▶ 22:56](https://youtu.be/UPbMs0fly4U?t=1376)
   - 若設 $\vec{E}$ 頻率為 $\omega$、$\vec{B}$ 頻率為 $\omega' \neq \omega$，代入法拉第定律 $\nabla\times\vec{E} + \frac{\partial\vec{B}}{\partial t} = \vec{0}$ 或無源安培定律後，兩項時間因子分別為 $e^{-i\omega t}$ 與 $e^{-i\omega' t}$，絕不可能對**任意時刻 $t$** 恆成立！故必有 $\omega' = \omega$。
2. **為何空間振幅 $\vec{E}\left(\vec{r}\right), \vec{B}\left(\vec{r}\right)$ 必須允許取複數值？** [▶ 24:30](https://youtu.be/UPbMs0fly4U?t=1470)
   - **反例（若強制空間振幅只取實數）**：取實部後物理場變成
     $$\vec{E}_{\text{物理}}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}\right)\cos\left(\omega t\right), \qquad \vec{B}_{\text{物理}}\left(\vec{r}, t\right) = \vec{B}\left(\vec{r}\right)\cos\left(\omega t\right)$$
     檢視其節點（場強為零的點 $\vec{r}_0$，即 $\vec{E}\left(\vec{r}_0\right) = \vec{0}$）：無論時間 $t$ 如何推移，因子 $\cos\left(\omega t\right)$ 都不會改變節點空間位置 $\vec{r}_0$——這種節點停駐不動的波是**駐波（standing wave）**（留待共振腔使用），絕非我們目前要研究的**行波（traveling wave）**！
   - **正解（允許 $\vec{E}\left(\vec{r}\right), \vec{B}\left(\vec{r}\right)$ 取複數值）** [▶ 27:06](https://youtu.be/UPbMs0fly4U?t=1626)：空間部分帶有複數相位後，與時間因子相乘並取實部，**空間座標 $\vec{r}$ 與時間 $t$ 才能攪和在同一三角函數相位內**，使特定節點的空間位置隨時間推移而移動——這才得到真正的行波解！

（下集第 106 集將續推亥姆霍茲方程並解出無源區中的單頻平面電磁行波。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」2-2 錄影逐字稿（whisper large-v3-turbo，28:26）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.1.2、§9.2.1–§9.2.2 整理。*

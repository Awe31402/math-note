---
course: 理論力學（二）（中興大學物理系，林立）
episode: 73
lecture: 9-2（地表附近之運動方程）
date: —
video: https://youtu.be/wYb-Uapxcvg
notes: 課本 `Thornton & Marion` Ch. 10 §§10.3–10.4 (pp. 392–396)
---

# 第 73 集 · 9-2：地表附近之運動方程 [▶ 影片](https://youtu.be/wYb-Uapxcvg)

← 上一集：[72](72-equation-of-motion-in-rotating-frame.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[74](74-equation-of-motion-near-earth-surface-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 73 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:47，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§10.3–10.4, pp. 392–396
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「真力」聽成「真理／真例」、「假想力」聽成「加項力／假想例／加上力」、「非慣性系」聽成「非冠性系／非冠心系／飛慣性系」、「慣性系」聽成「冠性系」、「離心力」聽成「明星力／零行力」、「柯氏力」聽成「科世力（Corealis Force）」、「質點」聽成「指點／值點」、「常向量」聽成「長向量／長相量」、「剛體」聽成「鋼體」、「歲差」聽成「碎它」、「地心／球心」聽成「球星」、「台中市」聽成「台中式」、「子午線」聽成「子五線／植物線／子物線」、「經度／緯度」聽成「京都／精度／尾度」、「切線／相切」聽成「香切」、「餘角公式」聽成「宇角公式」、「大 $R$（$\vec R$）」聽成「大馬」等。11:15–16:50、20:50–22:07、27:50–28:40、30:40–31:30、37:00–38:50、44:25–44:55、47:30–50:15 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上半場先逐一釐清[第 72 集](72-equation-of-motion-in-rotating-frame.md)導出的四項假想力物理意義，並透過「質點黏在純等角速度轉動系上不動」的特例，嚴格印證 $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$ 正是與向心力抵消的**離心力**。下半場正式套用到**地球表面附近**：建立四項合理近似，於北緯 $\lambda$（以台中市北緯 $24^\circ$ 為例）架設南（$x$）、東（$y$）、上（$z$）右手地面轉動參考系，求得地球自轉角速度 $\vec\omega$ 與地心至地表原點位置向量 $\vec R$ 在兩參考系中的分量，並算出原點加速度 $\ddot{\vec R}_f$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 四項假想力的物理解說與離心力檢驗](#1-四項假想力的物理解說與離心力檢驗)
- [2. 地表附近運動的四項近似與座標系架設](#2-地表附近運動的四項近似與座標系架設)
  - [2.1 四項理想化近似](#21-四項理想化近似)
  - [2.2 地心慣性系與地表右手轉動參考系](#22-地心慣性系與地表右手轉動參考系)
- [3. 角速度與地表原點加速度的分量表達](#3-角速度與地表原點加速度的分量表達)
  - [3.1 地球自轉角速度在地面系的分量](#31-地球自轉角速度在地面系的分量)
  - [3.2 原點位置向量與兩次微分](#32-原點位置向量與兩次微分)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 四項假想力物理意義 | [▶ 00:00](https://youtu.be/wYb-Uapxcvg?t=0) | 逐項說明四項假想力；特例驗證 $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$ 為離心力 | §10.3 (pp. 392–393) |
| 地表近似與座標系架設 | [▶ 16:53](https://youtu.be/wYb-Uapxcvg?t=1013) | 四項近似；地心慣性系 $x'y'z'$ 與地表（台中市北緯 $24^\circ$）南、東、上右手系 $xyz$ | §10.4 Fig. 10-5 (pp. 395–396) |
| $\vec\omega$ 在地面系的分量 | [▶ 28:43](https://youtu.be/wYb-Uapxcvg?t=1723) | 由子午面幾何投影得 $\vec\omega = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$（北半球） | §10.4 (p. 396) |
| $\vec R$ 與原點加速度 $\ddot{\vec R}_f$ | [▶ 39:21](https://youtu.be/wYb-Uapxcvg?t=2361) | 寫出 $\vec R$ 在慣性系與地面系分量，對時間微分兩次得 $\ddot{\vec R}_f$ | §10.4 Eq. (10.31) (p. 396) |

> **符號沿用[第 72 集](72-equation-of-motion-in-rotating-frame.md)並對齊[第 74 集](74-equation-of-motion-near-earth-surface-continued.md)**：地心慣性系（白系，有撇）$\hat e_x', \hat e_y', \hat e_z'$；地表轉動系（紅系，無撇）$\hat e_x$（南）、$\hat e_y$（東）、$\hat e_z$（上）；北緯緯度 $\lambda$；地球半徑 $R_E$；地球自轉角速率 $\omega$。

---

## 1. 四項假想力的物理解說與離心力檢驗

[▶ 00:00](https://youtu.be/wYb-Uapxcvg?t=0)

回顧上集導出的轉動參考系運動方程（「四假一真」）：

$$
m\vec a_{rot} = \vec F - m\ddot{\vec R}_f - m\,\dot{\vec\omega}\times\vec r - m\,\vec\omega\times\left(\vec\omega\times\vec r\right) - 2m\,\vec\omega\times\vec V_{rot}
$$

逐一檢視四項假想力的物理來源：

1. **平移加速度假想力 $-m\ddot{\vec R}_f$**：來自非慣性系原點相對於慣性系的平移加速度。若無轉動（$\vec\omega \equiv \vec 0 \implies \dot{\vec\omega} = \vec 0$），後三項全消失，退回高中與大一熟悉的純加速參考系。
2. **角加速度假想力 $-m\,\dot{\vec\omega}\times\vec r$**：來自參考系轉動角速度隨時間改變（大小或方向變化）；若為等角速度轉動（$\vec\omega = \text{常向量} \implies \dot{\vec\omega} = \vec 0$），此項消失。
3. **離心力 $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$**：如何嚴格確認它就是離心力？老師構造一個能凸顯此項的特例 [▶ 02:35](https://youtu.be/wYb-Uapxcvg?t=155)：
   - 令質點相對於紅系（轉動參考系）**靜止不動**（像雙胞胎般黏在一起），故 $\vec r = \text{常向量} \implies \vec V_{rot} = \vec 0,\ \vec a_{rot} = \vec 0$；
   - 再令紅系無平移（$\dot{\vec R}_f = \vec 0,\ \ddot{\vec R}_f = \vec 0$）且做等角速度純轉動（$\dot{\vec\omega} = \vec 0$）。
   - 運動方程立刻簡化為：
     $$
     \vec 0 = \vec F - m\,\vec\omega\times\left(\vec\omega\times\vec r\right)
     $$
   - **物理解讀**：在慣性系看來，質點正跟著紅系做等速率圓周運動，必然有一個指向轉軸的真力 $\vec F$ 提供**向心力**；但在紅系裡的觀察者看到質點靜止（$\vec a_{rot} = \vec 0$），若堅持套用 $m\vec a_{rot} = \vec F_{\text{eff}}$，就必須加上一個與向心力大小相等、方向相反（背離轉軸向外）的假想力將 $\vec F$ 抵消——正是 **$-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$（離心力）**！
4. **柯氏力（Coriolis force）$-2m\,\vec\omega\times\vec V_{rot}$**[▶ 10:29](https://youtu.be/wYb-Uapxcvg?t=629)：只有質點相對於轉動參考系在移動（$\vec V_{rot} \neq \vec 0$）時才出現，正是解釋北半球熱帶氣旋反時針旋轉、南半球順時針旋轉的關鍵。

---

## 2. 地表附近運動的四項近似與座標系架設

### 2.1 四項理想化近似

[▶ 16:53](https://youtu.be/wYb-Uapxcvg?t=1013)

將上述方程應用到地球表面附近的質點運動前，先做四項必要的近似（否則問題極端複雜無法解析求解）：

1. **只考慮地球自轉**：忽略地球繞太陽公轉、太陽系繞銀河系中心公轉及更高層級的天體運動。
2. **地球為正圓球形剛體**：忽略地球扁率、地震與潮汐變形。
3. **地球自轉為等角速度運動**：忽略自轉快慢微調與自轉軸進動（歲差），令 **$\vec\omega = \text{常向量} \implies \dot{\vec\omega} = \vec 0$**（消去角加速度假想力）。
4. **外力僅考慮地球萬有引力**：忽略月球、太陽、其他行星、小行星與彗星的引力，並忽略質點對地球的反作用力回饋——如此一來，**地心參考系（不隨地球自轉）即可視為良好的慣性系**！

---

### 2.2 地心慣性系與地表右手轉動參考系

[▶ 19:59](https://youtu.be/wYb-Uapxcvg?t=1199)

架設兩組直角座標系（對應課本 Fig. 10-5, p. 396）：

- **地心慣性系（白系，$x'y'z'$）**：原點固定於地球球心，不跟著地球自轉；$x'y'$ 平面即赤道平面，$z'$ 軸指向北極（即地球自轉角速度 $\vec\omega$ 的方向）。
- **地表轉動參考系（紅系，$xyz$）**：固定在地球表面某城市（例如**台中市，北緯 $\lambda \approx 24^\circ$**，經線／子午線與北緯線的交點），與地球像剛體般一起轉動：
  - **$\hat e_z$（上方）**：由地心沿徑向向外垂直地表（鉛直向上）。
  - **$\hat e_x$（南方）**：在台中這一點與子午線（經線）相切，指向**正南**（位於 $z'$ 軸與該子午線共構的平面內）。
  - **$\hat e_y$（東方）**：在台中這一點與緯線相切，指向**正東**（與 $xz$ 平面垂直）。
  - 三軸構成**右手直角座標系**，且 $xy$ 平面即當地水平面（與球面在原點相切）。

此時，將轉動系運動方程兩邊消去 $m$ 並代入 $\dot{\vec\omega} = \vec 0$，成為 [▶ 28:43](https://youtu.be/wYb-Uapxcvg?t=1723)：

$$
\boxed{\vec a_{rot} = \vec a_f - \ddot{\vec R}_f - \vec\omega\times\left(\vec\omega\times\vec r\right) - 2\,\vec\omega\times\vec V_{rot}}
$$

（注意：紅系原點到地心的距離 $\lvert\vec R\rvert = R_E$ 雖不變，但方向隨地球自轉不斷改變，故 **$\ddot{\vec R}_f \neq \vec 0$** 不可忽略！）

---

## 3. 角速度與地表原點加速度的分量表達

### 3.1 地球自轉角速度在地面系的分量

[▶ 31:30](https://youtu.be/wYb-Uapxcvg?t=1890)

因地球等角速度自轉，$\vec\omega$ 是常向量，在慣性系裡直接就是 $\vec\omega = \omega\,\hat e_z'$（$\omega \equiv \lvert\vec\omega\rvert$）。要寫成地面系（紅系）分量，取通過地心、北極與台中的子午面側面剖圖 [▶ 33:56](https://youtu.be/wYb-Uapxcvg?t=2036)：

- $\vec\omega$ 平行於 $z'$ 軸，完全躺在 $xz$ 平面內，與指入黑板平面的 $\hat e_y$ 垂直，故 **$y$ 分量為 $0$**。
- $\vec\omega$ 與 $\hat e_z$ 夾角為 $\dfrac{\pi}{2} - \lambda$，故 $z$ 分量為 $\omega\cos\left(\dfrac{\pi}{2} - \lambda\right) = +\omega\sin\lambda$。
- $\vec\omega$ 與 $-\hat e_x$ 夾角為 $\lambda$（與 $+\hat e_x$ 夾角為 $\pi - \lambda$），故 $x$ 分量為 $-\omega\cos\lambda$。

合起來得（**僅適用於北半球**，北緯 $\lambda$）：

$$
\boxed{\vec\omega = \omega\,\hat e_z' = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z}
$$

---

### 3.2 原點位置向量與兩次微分

[▶ 39:51](https://youtu.be/wYb-Uapxcvg?t=2391)

先列出地表質點相對於地面系的位置與速度：

$$
\vec r = x\,\hat e_x + y\,\hat e_y + z\,\hat e_z, \qquad \vec V_{rot} = \left(\frac{d\vec r}{dt}\right)_{rot} = \left(\dot x\right)_r\hat e_x + \left(\dot y\right)_r\hat e_y + \left(\dot z\right)_r\hat e_z
$$

再看地心指向地表原點的位置向量 $\vec R$（長度為地球半徑 $R_E \approx 6300\ \text{km}$）：
- **在地面系中**極為簡單：
  $$
  \vec R = R_E\,\hat e_z
  $$
- **在慣性系中**：隨地球自轉，$\vec R$ 繞 $z'$ 軸掃出一個圓錐面（從北極上方俯瞰 $x'y'$ 赤道面，原點沿半徑 $R_E\cos\lambda$ 的緯圓以等角速率 $\omega$ 轉動；取 $t = 0$ 時方位角為 $0$）[▶ 41:53](https://youtu.be/wYb-Uapxcvg?t=2513)：
  $$
  \vec R = R_E\left(\cos\lambda\cos\omega t\,\hat e_x' + \cos\lambda\sin\omega t\,\hat e_y' + \sin\lambda\,\hat e_z'\right)
  $$

在慣性系中對時間微分兩次（常數項 $R_E\sin\lambda\,\hat e_z'$ 微分消失，$\cos\omega t$、$\sin\omega t$ 微分兩次各出 $-\omega^2$，對應課本 Eq. (10.31), p. 396）[▶ 50:16](https://youtu.be/wYb-Uapxcvg?t=3016)：

$$
\boxed{\ddot{\vec R}_f = -\omega^2 R_E\cos\lambda\left(\cos\omega t\,\hat e_x' + \sin\omega t\,\hat e_y'\right)}
$$

> **課堂即時更正**[▶ 50:52](https://youtu.be/wYb-Uapxcvg?t=3052)：黑板寫下 $\ddot{\vec R}_f$ 第一行時，老師一度漏抄了公因子 $\cos\lambda$，隨即自行檢查發現並當場補上；在黑板最後一行亦先寫出其投影至地面系的表達式 $\ddot{\vec R}_f = -\omega^2 R_E\cos\lambda\left(\sin\lambda\,\hat e_x + \cos\lambda\,\hat e_z\right)$，詳細投影與各假想力分量展開留待下一集（[第 74 集](74-equation-of-motion-near-earth-surface-continued.md)）逐項完成。

---

## 4. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 離心力檢驗特例 | $\vec V_{rot} = \vec a_{rot} = \ddot{\vec R}_f = \dot{\vec\omega} = \vec 0 \implies \vec F - m\,\vec\omega\times\left(\vec\omega\times\vec r\right) = \vec 0$ | 與真向心力 $\vec F$ 抵消之向外假想力即離心力 |
| 地表四項近似 | ① 僅自轉 ② 正圓剛體 ③ 等角速度（$\dot{\vec\omega} = 0$）④ 僅地球重力 | 地心系（不隨地球轉）可視為慣性系 |
| 地表右手系（北緯 $\lambda$） | $\hat e_x$ 南、$\hat e_y$ 東、$\hat e_z$ 上 | 原點取於地表（如台中市北緯 $24^\circ$） |
| 地球自轉角速度 | $\vec\omega = \omega\,\hat e_z' = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$ | 位於 $xz$ 子午面內（無 $y$ 分量，北半球適用） |
| 地表原點位置與加速度 | $\vec R = R_E\,\hat e_z$，$\ddot{\vec R}_f = -\omega^2 R_E\cos\lambda\left(\cos\omega t\,\hat e_x' + \sin\omega t\,\hat e_y'\right)$ | 原點繞 $z'$ 軸做半徑 $R_E\cos\lambda$ 的等速率圓周運動 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\vec\omega$、$\vec r$、$\vec V_{rot}$ 與 $\ddot{\vec R}_f$ 的分量展開 | [第 74 集（9-3）](74-equation-of-motion-near-earth-surface-continued.md)：展開全部三方向分量式、比較各項數量級，化簡出 $\vec a_{rot} \approx \vec g - 2\,\vec\omega\times\vec V_{rot}$ |
| 地面參考系設定（南、東、上） | [第 76–78 集](76-coriolis-force-effects.md)（柯氏力效應）與第 79 集（傅科擺） |

---

## 附：本集一句話總結

> **先用純轉動特例驗明 $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$ 為離心力，再於北緯 $\lambda$ 地表架設「南 $x$、東 $y$、上 $z$」右手轉動參考系，求得 $\vec\omega = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$ 與地表原點的向心加速度 $\ddot{\vec R}_f$，替下一集寫出完整地表運動方程做好準備。**

---

*筆記依據林立教授「理論力學（二）」9-2 錄影逐字稿（whisper large-v3-turbo，51:47）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§10.3–10.4 整理。*

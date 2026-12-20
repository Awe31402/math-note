---
course: 電磁學（三）（中興大學物理系）
episode: 121
lecture: 電磁學（三）7-3 導體與絕緣體的介電常數
date: 2021-11-18（YouTube 上傳日）
video: https://youtu.be/qEYMFl94KQE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.3 The Frequency Dependence of Permittivity（pp. 420–424，Eqs. 9.161–9.174，Fig. 9.22，德魯德公式、電漿頻率與反常色散）（PDF pp. 439–443）
---

# 第 121 集 · 電磁學（三）7-3：導體與絕緣體的介電常數（平均吸收功率分析、複電導率與德魯德公式、電漿角頻率與短波電離層通訊、絕緣體共振吸收與反常色散）[▶ 影片](https://youtu.be/qEYMFl94KQE)

← 上一集：[120（電磁波對介質的極化）](120-em-wave-polarization-of-media.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[122（波導管）](122-waveguides-introduction.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 121 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（41:58，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.4.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（電離層短波通訊、假微觀模型群速率警示）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集兩段安靜板書／學生提問空檔出現 whisper 幻覺字幕（`14:00–17:25` 與 `23:43–27:40` 出現「中文字幕——YK」「食品」「中文字幕 李宗盛」「杨栋梁」「请不吝点赞 订阅 转发 打赏支持明镜」「谢谢观看」「糊塗」等），正文略過。其餘聽錯：「$\tilde{\theta}$」→ θ的推透、「$\tilde{\chi}_e$」→ 开1推透／开一推头、「$\tilde{\varepsilon}_r$」→ YR推特／Y2推头／一普通推头、「$\tilde{\phi}$」→ C推头、「束縛電子」→ 复复电子／束缚电磁、「阻尼」→ 阻谜、「近似」→ 禁止、「德魯德公式（Drude formula）」→ Drew的公式／JUD的公式、「電漿角頻率 $\omega_p$」→ 电将／电疆／电章角频率、「等離子體」→ 等离子体（正確）、「電離層」→ 电离层／电力层、「$\omega_j$」→ MJ（30:54 講者自覺口誤立刻更正為 $\omega_j$）、「反常色散」→ 反常色散（正確）、「相速度／群速率」→ 像素度／群速率、「假微觀」→ 假围观。

---

## 本集概要

延續[第 120 集](120-em-wave-polarization-of-media.md)的受阻尼簡諧振子極化模型，本集分類剖析**導體**與**絕緣體**的複介電常數行為：
1. **平均做功功率與雙相位角辨析**：由 $\overline{\mathcal{P}} = \frac{1}{2}\omega\varepsilon_0\left|\tilde{\chi}_e\right|\left|E_0\right|^2\sin\tilde{\theta}$ 可見低頻電磁波一般較易穿透、高頻損耗較大；絕緣體忽略束縛電子阻尼則虛部歸零、無損耗。並區分 $\tilde{\varepsilon}_r$ 相位角 $\tilde{\phi}$ 與 $\tilde{\chi}_e$ 相位角 $\tilde{\theta}$（差一個 $+1$，但虛部為零時兩者同時歸零）。
2. **第一類：導體之複電導率、德魯德公式與電漿角頻率 $\omega_p$**：
   - 將導電電子列為 $j = 0$ 類（$\omega_0 = 0$），與現象安培定律對照導出一般頻率之**複數電導率** $\tilde{\sigma}_c\left(\omega\right) = \frac{N f_0 e^2}{m\left(\gamma_0 - i\omega\right)}$；平時實數歐姆定律是取**直流極限（$\omega \to 0^+$）**之**德魯德公式** $\sigma_c = \frac{N f_0 e^2}{m\gamma_0}$（自由電子阻尼 $\gamma_0$ 相對最大且絕不可忽略！）。
   - **高頻極限（$\omega \gg \omega_j$）**：$\tilde{\varepsilon}_r \approx 1 - \frac{\omega_p^2}{\omega^2}$（電漿角頻率 $\omega_p = \sqrt{\frac{N Z e^2}{m\varepsilon_0}}$）。在窗口 $\omega_j < \omega < \omega_p$ 內，$\tilde{\varepsilon}_r$ 為**負實數** $\implies \vec{k}$ 成純虛數、波衰減並反射（呼應[第 119 集](119-review-summary-and-corrections.md)伏筆），此即**短波無線電藉電離層反射通訊**之物理原理！
3. **第二類：絕緣體之共振吸收與反常色散**：遠離所有 $\omega_j$ 時因 $\gamma_j$ 極小，無耗散是極佳近似；但當 $\omega$ 逼近某束縛電子自然頻率 $\omega_j$ 時，虛部出現強烈吸收峰（峰值略在 $\omega_j$ 左側）、實部呈現隨頻率急遽下降的**反常色散（anomalous dispersion）**，且共振右側出現 $n < 1$（相速度超光速但無妨；若模型算出群速度超光速則係假微觀模型本身失效）。

---

## 1. 平均吸收功率與雙相位角辨析

[▶ 00:00](https://youtu.be/qEYMFl94KQE?t=0)

承[第 120 集](120-em-wave-polarization-of-media.md)稀薄電子密度近似（$\vec{E}_{\mathrm{tot}} \approx \vec{E}_{\text{外}}$），電磁波對單位體積介質做功功率的單週期時間平均為：
$$\overline{\mathcal{P}} = \frac{1}{2}\omega\varepsilon_0\left|\tilde{\chi}_e\right|\left|E_0\right|^2\sin\tilde{\theta}, \qquad \tilde{\theta} = \arctan\left(\frac{\mathrm{Im}\left[\tilde{\chi}_e\right]}{\mathrm{Re}\left[\tilde{\chi}_e\right]}\right)$$

- **頻率與穿透趨勢**：式中直接乘有因子 $\omega$（雖然 $\tilde{\theta}$ 也是 $\omega$ 的函數，但 $\sin\tilde{\theta}$ 受限於 $\left[0, 1\right]$ 變動幅度有限，屬次要因素），故一般而言無論導體或絕緣體，**低頻電磁波損耗較小、較易穿透，高頻損耗較大**（與[第 119 集](119-review-summary-and-corrections.md)勘誤結論完全一致）。
- **無損耗極限**：若 $\mathrm{Im}\left[\tilde{\chi}_e\right] = 0$（絕緣體忽略極微小的束縛電子阻尼），則 $\tilde{\theta} = 0 \implies \overline{\mathcal{P}} = 0$，還原過去絕緣介質無損耗之良好近似。
- **$\tilde{\phi}$ 與 $\tilde{\theta}$ 之辨析** [▶ 05:09](https://youtu.be/qEYMFl94KQE?t=309)：因 $\tilde{\varepsilon}_r = 1 + \tilde{\chi}_e$ 相差實數 $1$，故上週定義之 $\tilde{\varepsilon}_r$ 相位角 $\tilde{\phi}$ 與本集 $\tilde{\chi}_e$ 相位角 $\tilde{\theta}$ 數值不同；但兩者共享關鍵性質：**虛部為零 $\iff$ 相位角為零**。

---

## 2. 第一類：導體——複電導率、德魯德公式與電漿角頻率

[▶ 06:12](https://youtu.be/qEYMFl94KQE?t=372)

### 2.1 分離導電電子與束縛電子、推導複電導率與德魯德公式

不失一般性，將原子中無束縛的**導電電子**歸為第 $j = 0$ 類（$\omega_0 = 0$，數目 $f_0$），其餘 $j \neq 0$ 為束縛電子（$\omega_j > 0$，滿足 $f_0 + \sum_{j\neq 0} f_j = Z$），將複相對介電常數拆成兩部分：
$$\tilde{\varepsilon}_r = \underbrace{1 + \frac{N e^2}{m\varepsilon_0}\sum_{j\neq 0}\frac{f_j}{\omega_j^2 - \omega^2 - i\gamma_j\omega}}_{\tilde{\varepsilon}_{r,\text{束縛}}} + \underbrace{\frac{N e^2}{m\varepsilon_0}\frac{f_0}{-\omega^2 - i\gamma_0\omega}}_{\tilde{\varepsilon}_{r,\text{自由}}}$$

與現象安培定律 $\nabla\times\vec{H} = \sigma_c\vec{E} + \varepsilon\frac{\partial\vec{E}}{\partial t}$ 逐項對應（$\tilde{\varepsilon}_{r,\text{束縛}}$ 對應實部位移電流項，$\tilde{\varepsilon}_{r,\text{自由}}$ 乘上 $-i\omega\varepsilon_0$ 對應傳導電流項 $\sigma_c\vec{E}$）[▶ 09:48](https://youtu.be/qEYMFl94KQE?t=588)：
$$\tilde{\sigma}_c\left(\omega\right) = -i\omega\varepsilon_0\,\tilde{\varepsilon}_{r,\text{自由}} = \frac{N f_0 e^2}{m}\frac{-i\omega}{-\omega^2 - i\gamma_0\omega} = \frac{N f_0 e^2}{m}\frac{1}{\gamma_0 - i\omega}$$

- **深刻發現**：在假微觀簡諧振子模型下，一般頻率的電導率 $\tilde{\sigma}_c\left(\omega\right)$ 其實也帶有虛部！
- **德魯德公式（Drude formula）** [▶ 11:57](https://youtu.be/qEYMFl94KQE?t=717)：平時歐姆定律所用的實數電導率，乃是取**直流電極限（$\omega \to 0^+$）**之結果：
  $$\sigma_c = \frac{N f_0 e^2}{m\gamma_0}$$
- **阻尼係數規律** [▶ 12:58](https://youtu.be/qEYMFl94KQE?t=778)：原子中束縛越緊的電子阻尼 $\gamma_j$ 越小、越鬆越大；完全不受束縛的導電電子阻尼 $\gamma_0$ 相對最大且**絕不可忽略**（若設 $\gamma_0 = 0$，直流電導率立刻發散！）。

### 2.2 導體之高頻極限、電漿角頻率 $\omega_p$ 與短波通訊

[▶ 17:30](https://youtu.be/qEYMFl94KQE?t=1050)

考慮高頻極限：外加電磁波角頻率 $\omega$ 遠大於所有束縛電子的自然振盪角頻率 $\omega_j$（與阻尼 $\gamma_j$），此時束縛項與自由項之分母皆由 $-\omega^2$ 主導，合併所有電子數 $f_0 + \sum_{j\neq 0} f_j = Z$：
$$\tilde{\varepsilon}_r\left(\omega\right) \approx 1 - \frac{N Z e^2}{m\varepsilon_0\omega^2} = 1 - \frac{\omega_p^2}{\omega^2}, \qquad \omega_p \equiv \sqrt{\frac{N Z e^2}{m\varepsilon_0}}$$
其中 $\omega_p$ 稱為**電漿角頻率（plasma frequency）**（大陸教科書稱「等離子體角頻率」）。

- **呼應[第 119 集](119-review-summary-and-corrections.md)伏筆（$\tilde{\varepsilon}_r$ 取負實數！）** [▶ 19:04](https://youtu.be/qEYMFl94KQE?t=1144)：
  - 當存在頻率窗口同時滿足 $\omega > \omega_j$（所有 $j$）且 $\omega < \omega_p$ 時，$\tilde{\varepsilon}_r$ 為**負實數**！
  - 於是 $\vec{k}\cdot\vec{k} = \omega^2\mu\tilde{\varepsilon} < 0 \implies \vec{k}$ 變為**純虛數向量**（實部為零、只有虛部），電磁波無法深入傳播而迅速衰減，從能量角度幾乎**全被反射回來**！
- 【口頭】**應用：電離層與短波無線電通訊** [▶ 20:38](https://youtu.be/qEYMFl94KQE?t=1238)：
  - 地球大氣層上方的**電離層**可視為電漿；
  - 長波（低頻）穿透力強，短波（高頻）沿地表直線路徑不易穿透障礙物，但將短波打向高空電離層，只要頻率落於電離層 $\tilde{\varepsilon}_r < 0$ 之區間，電波便會從電離層反射回遠方地面，達成越洋短波通訊！

---

## 3. 第二類：絕緣體——共振吸收、反常色散與相速度超光速

[▶ 27:43](https://youtu.be/qEYMFl94KQE?t=1663)

絕緣體內無導電電子，所有電子皆為束縛電子（$\omega_j > 0$）：
$$\tilde{\varepsilon}_r\left(\omega\right) = \underbrace{1 + \frac{N e^2}{m\varepsilon_0}\sum_j \frac{f_j\left(\omega_j^2 - \omega^2\right)}{\left(\omega_j^2 - \omega^2\right)^2 + \gamma_j^2\omega^2}}_{\mathrm{Re}\left[\tilde{\varepsilon}_r\right]} + i\underbrace{\frac{N e^2}{m\varepsilon_0}\sum_j \frac{f_j\gamma_j\omega}{\left(\omega_j^2 - \omega^2\right)^2 + \gamma_j^2\omega^2}}_{\mathrm{Im}\left[\tilde{\varepsilon}_r\right] \ge 0}$$

### 3.1 兩種頻率區段總對比

| 情況 | 頻率條件 | 虛部 $\mathrm{Im}\left[\tilde{\varepsilon}_r\right]$ 與耗散 | 實部 $\mathrm{Re}\left[\tilde{\varepsilon}_r\right]$ 與色散 |
|---|---|---|---|
| **一般正常情況** | $\omega$ 遠離所有 $\omega_j$ | 因 $\gamma_j$ 極小，虛部 $\approx 0$；**幾乎無耗散**（過去「絕緣體無損耗」之良好近似） | 隨 $\omega$ 緩慢上升（**正常色散**） |
| **特殊共振情況** | $\omega$ 逼近某特定 $\omega_j$ | 該項分母極小，虛部呈現強烈局域極大值（峰值略在 $\omega_j$ 左側一點點）$\implies$ **絕緣體中亦發生明顯吸收與衰減！** | 於共振區 $\omega_1 < \omega < \omega_2$ 內隨 $\omega$ 增加而急遽下降（**反常色散**） |

### 3.2 反常色散與超光速辨析

[▶ 34:04](https://youtu.be/qEYMFl94KQE?t=2044)

- **反常色散（anomalous dispersion）**：一般情況下折射率 $n\left(\omega\right)$ 隨 $\omega$ 增加而緩慢上升；但在共振頻率附近的區間 $\left(\omega_1, \omega_2\right)$ 內，$\mathrm{Re}\left[\tilde{\varepsilon}_r\right]$ 與折射率 $n\left(\omega\right)$ 反其道而行、隨 $\omega$ 增加而下降，稱為反常色散（對應 Griffiths Fig. 9.22）。
- **相速度超光速 vs. 群速度警示** [▶ 36:08](https://youtu.be/qEYMFl94KQE?t=2168)：
  - 在共振點右側區域，$\mathrm{Re}\left[\tilde{\varepsilon}_r\right] < 1$（通常仍 $> 0$），導致折射率 $n < 1$、相速率 $v_p = \frac{c}{n} > c$；
  - **相速率超光速完全無妨**，因為真正傳遞能量與訊息的是**群速率 $v_g$**；
  - 【口頭】講者幽默提醒：萬一用這個假微觀古典振子模型算出**群速率超光速**，**千萬別興奮以為發現了新物理**——應立刻回頭檢討模型，因為本模型先天只是古典假微觀近似（並非真正正確的量子理論），出現瑕疵一點也不奇怪！

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」7-3 錄影逐字稿（whisper large-v3-turbo，41:58）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.4.3 整理。*

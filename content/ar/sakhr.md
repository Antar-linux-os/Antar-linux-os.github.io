<h1>صخر — سطح مكتب عربي تقدر تثبّته</h1>

<p style="font-size:19px;color:#cfe0d6">ديبيان 13 مع كيدي بلازما 6 وسطح مكتبنا العربي: شاشة الإقلاع، شاشة الدخول، اللوحة، ساعة واحدة بالأرقام العربية على توقيت القاهرة، ومُثبِّت رسومي بالعربية مشيناه من أوله إلى آخره قبل ما ننشر النسخة دي.</p>

<p><a class="btn primary" href="#download">نزّل v0.1.0-pre</a> &nbsp; <a class="btn ghost" href="install.html">طريقة التثبيت</a></p>

<div class="two">
  <div class="card"><h3>اللي اتأكدنا منه بالصور</h3><p>الجلسة الحية بتقلع لسطح المكتب عند 1280x800 تحت المحاكاة. شاشة الدخول واللوحة والساعة بالعربي. المُثبِّت مشيناه على قرص فارغ من صفحة الموقع لآخر صفحة. والنظام المثبَّت رجع بـ<code>ar_EG.UTF-8</code> لكل فئة لغة، بما فيها <code>LC_NUMERIC</code> و<code>LC_TIME</code>، وبـ<code>Africa/Cairo</code> كتوقيت. الحجم المثبَّت ٣٫٥ جيجا على قسم جذر ١٨ جيجا.</p></div>
  <div class="card"><h3>اللي لسه ما اتأكدش</h3><p>العتاد الحقيقي: كل اللي فوق كان تحت محاكاة QEMU بعرض برمجي. مفيش طبقة أندرويد في النسخة دي. وزر "Toggle log" في صفحة التثبيت لسه إنجليزي، وده القيد رقم 16 في <code>docs/limitations.md</code> في المستودع.</p></div>
</div>

<h2>صور</h2>
<p>الاتنين من نسخة v0.1.0-pre نفسها.</p>

<div class="shots">
<figure><img src="../img/sakhr-desktop.jpg" alt="سطح مكتب صخر الحي"><figcaption><b>سطح المكتب الحي</b>خلفيتنا، لوحتنا، وساعة واحدة بالأرقام العربية على توقيت القاهرة.</figcaption></figure>
<figure><img src="../img/sakhr-install.jpg" alt="آخر صفحة في المثبت"><figcaption><b>نهاية التثبيت</b>آخر صفحة في المُثبِّت بعد مشوار كامل على قرص فارغ عند 1280x800.</figcaption></figure>
</div>

<h2 id="download">نزّل v0.1.0-pre</h2>

<div class="rel">
<h3>نسخة المنزل — ٦٤ بت</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">SakhrOS-v0.1.0-pre-amd64.iso · ١٫٢١ جيجا (1,295,843,328 بايت) · ديبيان 13، بلازما 6</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/SakhrOS/releases/download/v0.1.0-pre/SakhrOS-v0.1.0-pre-amd64.iso">تحميل مباشر</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/SakhrOS/releases/tag/v0.1.0-pre">ملاحظات الإصدار</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>14c1520dbb86a875385548f9e11e44ea373e66a86f4d442e981b08f8ec90e8c2</code>
</div>

<div class="note">اتأكد من البصمة قبل ما تكتب الصورة: <code>sha256sum SakhrOS-v0.1.0-pre-amd64.iso</code> على لينكس، و<code>certutil -hashfile &lt;file&gt; SHA256</code> على ويندوز. قارنها بالسطر اللي فوق.</div>

<h2 id="light">النسخة الخفيفة — للأجهزة القديمة</h2>
<p>ديبيان 12 على 32 بت بواجهة XFCE بنفس الهوية: الكف على الخط العربي، واللوحة تحت، وساعة واحدة بالأرقام العربية على توقيت القاهرة، ومحرك شاشة SiS 330 جوه عشان شاشة اللابتوب القديم تشتغل من أول إقلاع. المثبّت كلفارس بالعربي، والصورة فيها سنابتك مدير حزم بالعربي.</p>
<div class="rel">
<h3>النسخة الخفيفة — 32 بت</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">SakhrOS-light-i386.hybrid.iso · 763 MiB (800,063,488 بايت) · ديبيان 12، XFCE</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/SakhrOS/releases/download/v0.1.0-pre-light-2/SakhrOS-light-i386.hybrid.iso">تحميل مباشر</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/SakhrOS/releases/tag/v0.1.0-pre-light-2">ملاحظات الإصدار</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>4281d9590f26b8b30abd76324f80a94c870513169501a696ffa755369b58dc20</code>
<p style="font-size:13px;color:#9db3a8">الجديد في النسخة دي: إيفنس بيفتح ملف PDF لما تدوس عليه مرتين، وستة عناصر في القائمة كانت إنجليزي بقت عربي، و«إغلاق» و«المعمارية» في سنابتك بقوا عربي، وVLC متظبّط على Xv عشان الفيديو يشتغل على بنتيوم 4، وفي عنصر في القائمة اسمه <b>تقرير الرسوميات</b> بيطبع تلاتة سطور عن الشاشة تصوّرها وتبعت.</p>
<p style="font-size:13px;color:#9db3a8;margin:10px 0 0">ومتاحة كمان على archive.org: <a href="https://archive.org/details/antarlinuxos-light-0-1-0-pre-2">antarlinuxos-light-0-1-0-pre-2</a></p>
</div>
<p style="font-size:13px;color:#9db3a8">الجهاز اللي النسخة دي ليه: معالج من طبقة Pentium 4، حوالي 768 ميجا رام، شريحة عرض زي SiS 330 من غير GPU نافع، و5 جيجا مساحة على الأقل. لو جهازك أقوى، النسخة الأساسية أنسب.</p>
<p style="font-size:13px;color:#9db3a8"><b>لسه ما تمّش:</b> المثبّت بالعربي، لكن صفحة لوحة المفاتيح بتسمّي التخطيطات بالأسماء اللي XKB بيسميها بيها (Albanian, Amharic, Arabic (QWERTY) ...) وهي إنجليزي، لأن الأسماء دي مش في أي كتالوج ترجمة؛ بتيجي من <code>/usr/share/X11/xkb/rules/evdev.xml</code> وفيه 984 وصف ومفيش ولا حرف عربي. تعريبها معناه توليد القائمة كلها بمسرد مصطلحات مراجَع، وده شغل لوحده متتبع في <a href="https://github.com/Antar-linux-os/SakhrOS/issues/31">المسألة 31</a>. وكمان النسبة وعدد الحزم في صفحة التثبيت بأرقام لاتينية (القيد 22)، وسنابتك مدير حزم مش متجر.</p>

<h2>قبل كده: AntarLinuxOS 1.0.0</h2>
<p>المنتج الأقدم، AntarLinuxOS 1.0.0 على Alpine Linux بواجهة LXQt، لسه متاح ببصماته: <a href="https://archive.org/details/antarlinuxos-1.0.0">الإصدار على archive.org</a>. الصفحات اللي تحت بتوصف المنتج ده إلا لو مكتوب غير كده.</p>

<h2>اقرأ أكتر</h2>
<ul>
<li><a href="install.html">طريقة التثبيت</a>: كتابة الذاكرة، الإقلاع، الجلسة الحية، المُثبِّت، أول تشغيل.</li>
<li><a href="https://github.com/Antar-linux-os/SakhrOS">الكود والمشاكل وملاحظات الإصدار</a>.</li>
<li><a href="changelog.html">سجل التغييرات</a>، <a href="qa.html">ضمان الجودة</a>، <a href="versioning.html">الإصدارات والوسوم</a>، <a href="roadmap.html">الخطة</a>.</li>
</ul>

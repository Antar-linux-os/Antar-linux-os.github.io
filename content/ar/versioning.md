<h1>الإصدارات والوسوم والإصدارات المنشورة</h1>

<h2>الإصدارات</h2>
<p><code>MAJOR.MINOR.PATCH</code>، في <code>antarlinux-kit/VERSION</code>. ذلك الملف هو المكان الوحيد الذي يعيش فيه الرقم: قوائم الإقلاع وبانر الطرفية وعناوين النوافذ ومتن الإصدار كلها تقرأه.</p>
<ul>
<li><code>PATCH</code> لإعادة بناء تصلح شيئاً دون تغيير ما هو النظام.</li>
<li><code>MINOR</code> لقدرة جديدة يراها المستخدم.</li>
<li><code>MAJOR</code> لتغيير يكسر طريقة تثبيت النظام أو استخدامه.</li>
</ul>

<h2>الوسوم والإصدارات</h2>
<ul>
<li>إصدار واحد لكل نسخة لكل رقم. والوسم <code>build-&lt;n&gt;</code>، يعدّ عبر المشروع كله، ولا يُعاد استخدامه.</li>
<li>العنوان <code>AntarLinuxOS &lt;version&gt;</code> لـ32 بت و<code>AntarLinuxOS 64 &lt;version&gt;</code> لـ64 بت. وكل بناء نُشر قبل أول إصدار مستقر تجريبي، وعنوانه يقول ذلك: <code>AntarLinuxOS beta &lt;version&gt;</code>، <code>AntarLinuxOS 64 beta &lt;version&gt;</code>، <code>AntarLinuxOS Pro beta &lt;version&gt;</code>.</li>
<li>النسخ التجريبية مرقّمة بترتيب نشرها لا بترتيب بنائها: <code>build-21</code> هو beta 0.1.1، و<code>build-20</code> هو beta 0.1.2، و<code>build-22</code> هو Pro beta 0.1.3، و<code>build-23</code> هو beta 0.1.4، و<code>build-25</code> هو beta 0.1.5، و<code>build-26</code> هو beta 0.1.6، و<code>build-27</code> هو beta 0.1.7، و<code>build-28</code> هو beta 0.1.8. و<code>build-20</code> و<code>build-21</code> أُنشئا في الثانية نفسها ونُشرا بفارق خمس عشرة ثانية، ولهذا يضع ترتيب النشر 21 أولاً.</li>
<li>ملف ISO واحد و<code>SHA256SUMS.txt</code> واحد لكل إصدار، تحت 2 غيغابايت. والصورة لا تُقسَّم أبداً.</li>
<li>نسخة 64 بت تحمل وسم <code>latest</code>. ونسخة 32 بت لا تحمله.</li>
<li>الإصدار المنشور نهائي. وسَمه وملفاته لا تتغير أبداً. وإن كان الإصدار خاطئاً، فالإصدار التالي يصلحه.</li>
<li>يمكن تصحيح عنوان أو متن في مكانه حين يكون النص خاطئاً، ويُسجَّل التصحيح هنا. في 2026-12-10 أعاد المالك تسمية كل بناء منشور قبل 1.0.0 إلى ترقيم النسخ التجريبية أعلاه. والوسوم والملفات والأحجام والبصمات لم تُمس، وكل متن يقول الآن إن 1.0.0 يحل مكانه.</li>
<li>يمكن تصحيح متن الإصدار في مكانه حين يكون نصه خاطئاً، ويُلتزم التصحيح إلى هذا المستودع في الوقت نفسه.</li>
<li>المسودات يصنعها سير العمل، وتُفحص على <a href="qa.html">قائمة ضمان الجودة</a>، ولا تُنشر إلا بعد النظر في صورها.</li>
</ul>

<h2>الفروع</h2>
<ul>
<li><code>main</code> يحمل ما يحتاجه القارئ: الملف التعريفي والوثائق والصور والرخصة و<code>antarlinux-kit.txt</code>، الملف الواحد الذي يعيد بناء العدة.</li>
<li>مصادر العدة وسير عمل CI في <code>work/live-x86</code>؛ والملف المجمَّع في <code>main</code> يُعاد توليده منها بـ<code>antarlinux-kit/make-bundle.py</code>، فلا يختلف المجمَّع عن المصادر أبداً.</li>
<li>البناءات تُشغَّل من <code>test/live-x86</code> الذي يطابق <code>work/live-x86</code>.</li>
<li><code>main</code> محمي: لا دفع قسري ولا حذف. والتاريخ لا يُعاد كتابته.</li>
</ul>

<h2>ما تحتاجه خطوة النشر</h2>
<p>سير العمل لا يستطيع إنشاء إصدار هنا. قيس في 2026-12-10: وظيفة النشر تصل إلى <code>POST /releases</code> مع <code>Contents: write</code> مطبوعاً من العدّاء والمستودع مضبوطاً على القراءة والكتابة، وأي GitHub تجيب <code>HTTP 403: Resource not accessible by integration</code>، في مهمة طويلة وقصيرة alike. وتغيير إعداد أذونات سير العمل لا يحرّكها.</p>
<p>وما ينجح، وهو ما تستخدمه كل إصدارات اليوم:</p>
<ol>
<li>يُنشأ الإصدار بمفتاح المالك نفسه، كمسودة، وبالمتن الذي يولّده <code>antarlinux-kit/ci/publish-release.sh</code> من أدلة البناء نفسه. وفحوص السكربت تجري فعلاً: أسطر الإثبات، وحجم الـISO مقابل الحجم الذي أقلعه البناء، وملف واحد تحت 2 غيغابايت.</li>
<li>تُرفع الملفات بـ<code>.github/workflows/publish-assets.yml</code>، الذي ينزّل أثر <code>antar-&lt;arch&gt;-release</code> من البناء نفسه ويرفع الـISO و<code>SHA256SUMS.txt</code> إلى ذلك الإصدار. والرفع إلى إصدار قائم من عدّاء يعمل؛ أما إنشاؤه فلا. والعدّاء يطبع أيضاً عدد البايتات وSHA256 الذي حسبه من الملف الذي استلمه، فبصمة المتن دليل لا رقم مكتوب بيد.</li>
<li>تُنشر المسودة بالعنوان، ووسم <code>latest</code> لـ64 بت، وبلا علامة pre-release.</li>
</ol>

<h2>كيف يُصنع إصدار</h2>
<ol>
<li>غيّر العدة، والتزمها، وادفع إلى <code>test/live-x86</code>.</li>
<li>شغّل <code>build.yml</code> بـ<code>edition=light|pro</code> و<code>preflight=false</code> و<code>arch</code> و<code>boots=all</code> و<code>publish=false</code> والوسم والإصدار. و<code>publish=draft</code> و<code>publish=true</code> لا يمكن أن يعملا، للسبب أعلاه؛ وأثر البناء نفسه هو ما يُنشر.</li>
<li>نزّل الأدلة، وانظر في كل صورة، وافحص <a href="qa.html">قائمة ضمان الجودة</a>.</li>
<li>أنشئ المسودة بمفتاح المالك بـ<code>antarlinux-kit/ci/publish-release.sh</code>، وشغّل <code>publish-assets.yml</code> بالوسم ومعرّف التشغيل واسم الأثر، ثم انشر المسودة بالعنوان ووسم <code>latest</code> لـ64 بت وبلا علامة pre-release.</li>
<li>أضف الإصدار إلى <a href="changelog.html">سجل التغييرات</a>.</li>
</ol>

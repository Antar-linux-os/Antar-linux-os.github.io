<h2>أي برامج يحملها home، وأيها ينتظر في المتجر</h2>
<p>قائمته، مقصوصة بقاعدته هو: لا يُضاف إلا المهم، ومتصفح واحد لا اثنان، وحيث يؤدي برنامجان المهمة نفسها يُبقى الأكثر موثوقية وحده. وكل شيء مُتحقَّق منه على Alpine 3.25 (pkgs.alpinelinux.org، v3.25، x86_64).</p>
<p>ثلاثة أماكن يمكن أن يكون فيها البرنامج: <b>في الصورة</b> (يعمل بلا شبكة، ويكلّف مساحة في ISO)، أو <b>في المتجر</b> (نقرة واحدة، يحتاج شبكة، ولا يكلّف شيئاً في الصورة)، أو <b>غير معروض</b> (إما لأنه غير موجود لهذا النظام أو لأنه يكرر ما هو موجود).</p>

<h3>في الصورة</h3>
<table>
<tr><th>المهمة</th><th>البرنامج</th><th>لماذا هذا</th></tr>
<tr><td>التصفح</td><td><code>firefox</code></td><td>المتصفح الوحيد. Chromium المهمة نفسها؛ واحد يكفي.</td></tr>
<tr><td>الفيديو والصوت</td><td><code>vlc</code> مع <code>vlc-qt</code></td><td>يشغّل كل ما يضعه مستخدم ويندوز عليه، ويعرفونه. و<code>mpv</code> يشغّل الملفات نفسها بواجهة لا يعرفها أحد.</td></tr>
<tr><td>PDF</td><td><code>evince</code></td><td>يفتح PDF بنقرة مزدوجة بلا إعداد. و<code>okular</code> يحتاج حزم KDE للمهمة نفسها.</td></tr>
<tr><td>النصوص</td><td><code>mousepad</code></td><td>محرر XFCE: يفتح في ثانية، بلا مجلدات مشاريع. و<code>gedit</code> و<code>gnome-text-editor</code> و<code>kate</code> ثلاث نسخ أخرى من المهمة نفسها.</td></tr>
<tr><td>الحاسبة</td><td><code>galculator</code></td><td>نافذة واحدة ومفاتيح حاسبة. و<code>gnome-calculator</code> يجلب حزم GNOME للمفاتيح نفسها.</td></tr>
<tr><td>الأرشيف</td><td><code>xarchiver</code> مع <code>p7zip</code> و<code>unrar</code></td><td>انقر مرتين على <code>.zip</code> أو <code>.7z</code> أو <code>.rar</code> فيفتح. و<code>file-roller</code> المهمة نفسها بثوب GNOME.</td></tr>
<tr><td>الصور</td><td><code>ristretto</code></td><td>نقرة مزدوجة على صورة. و<code>gwenview</code> من KDE.</td></tr>
<tr><td>الصوت</td><td><code>pavucontrol</code></td><td>مستوى الصوت لكل برنامج، وهو الشيء الوحيد الذي لا يعرضه خلاط XFCE.</td></tr>
<tr><td>البلوتوث</td><td><code>blueman</code></td><td>اقتران سماعة من نافذة.</td></tr>
<tr><td>الشبكة</td><td><code>networkmanager</code> مع <code>xfce4-network-manager-plugin</code></td><td>واي فاي من الشريط، بلا طرفية. و<code>nm-tray</code> غير محزوم في 3.25.</td></tr>
<tr><td>الطباعة</td><td><code>cups</code> مع <code>system-config-printer</code></td><td>إضافة طابعة من نافذة. و<code>hplip</code> لـHP وحدها وهو كبير؛ مكانه المتجر لمن يملك واحدة.</td></tr>
</table>

<h3>في المتجر، نقرة واحدة، مع سطر لكل برنامج</h3>
<p><code>libreoffice-writer</code>، <code>libreoffice-calc</code>، <code>libreoffice-impress</code> (مستندات المكتب)، <code>thunderbird</code> (البريد)، <code>telegram-desktop</code> (المراسلة)، <code>qbittorrent</code> (التورنت)، <code>gimp</code> (تحرير الصور)، <code>inkscape</code> (الرسوم)، <code>audacity</code> (تحرير الصوت)، <code>obs-studio</code> (التسجيل والبث)، <code>kdenlive</code> (تحرير الفيديو)، <code>simple-scan</code> (الماسحات)، <code>hplip</code> (طابعات HP)، <code>wine</code> (برامج ويندوز).</p>
<p>وهي هنا لا في الصورة لأن كل واحدة إما كبيرة أو يحتاجها قليل، والصورة وصلت سقف حجمها.</p>

<h3>غير معروض</h3>
<table>
<tr><th>البند</th><th>السبب</th></tr>
<tr><td><code>chromium</code></td><td>متصفح ثانٍ؛ فايرفوكس هو الوحيد.</td></tr>
<tr><td><code>mpv</code></td><td>مشغّل فيديو ثانٍ.</td></tr>
<tr><td><code>okular</code>، <code>gwenview</code>، <code>kate</code>، <code>kdeconnect</code></td><td>حزم KDE، لمهام تغطيها الصورة ببرامج XFCE. و<code>kdeconnect</code> وحده بلا مقابل في XFCE؛ وهو مرشح لاحقاً لا الآن.</td></tr>
<tr><td><code>gedit</code>، <code>gnome-text-editor</code>، <code>gnome-calculator</code>، <code>gnome-calendar</code>، <code>gnome-clocks</code>، <code>file-roller</code></td><td>تكرار لبرامج أعلاه.</td></tr>
<tr><td><code>gnome-software</code> مع <code>flatpak</code></td><td>متجر تطبيقات ثانٍ بجانب متجرنا. السهولة تقول مكان واحد للتثبيت، ومتجرنا يشرح كل برنامج بجملة.</td></tr>
<tr><td><code>whatsapp-for-linux</code></td><td>غير محزوم في Alpine 3.25.</td></tr>
<tr><td><code>discord</code></td><td>غير محزوم في Alpine 3.25.</td></tr>
<tr><td><code>nm-tray</code></td><td>غير محزوم في Alpine 3.25.</td></tr>
<tr><td><code>ffmpeg</code>، <code>vlc-plugin-ffmpeg</code></td><td><code>ffmpeg</code> مكتبة هنا لا برنامج للمبتدئ؛ وVLC 3 يرتبط بها مباشرة ولا حزمة إضافة منفصلة في 3.25.</td></tr>
</table>

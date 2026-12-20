<h1>SakhrOS — an Arabic desktop you can install</h1>

<p style="font-size:19px;color:#cfe0d6">Debian 13 with KDE Plasma 6 and our own Arabic-first desktop: our splash, our greeter, our panel, a single Arabic-Indic clock on Cairo time, and a graphical installer in Arabic that we walked end to end before publishing this build.</p>

<p><a class="btn primary" href="#download">Download v0.1.0-pre</a> &nbsp; <a class="btn ghost" href="install.html">How to install</a></p>

<div class="two">
  <div class="card"><h3>Verified, with frames</h3><p>The live session boots to the desktop at 1280x800 under emulation. The greeter, the panel and the clock are Arabic. The installer was walked on a blank disk from the location page to the final page. The installed system came back with <code>ar_EG.UTF-8</code> for every locale category, <code>LC_NUMERIC</code> and <code>LC_TIME</code> included, and <code>Africa/Cairo</code> as its timezone. Installed size 3.5 GB on an 18 GB root.</p></div>
  <div class="card"><h3>Not verified</h3><p>Real hardware: everything above ran under QEMU with software rendering. There is no Android layer in this build. The "Toggle log" button on the install page is still English; that is limitation 16 in the repository's <code>docs/limitations.md</code>.</p></div>
</div>

<h2>Screenshots</h2>
<p>Both from the v0.1.0-pre image itself.</p>

<div class="shots">
<figure><img src="img/sakhr-desktop.jpg" alt="The SakhrOS live desktop"><figcaption><b>The live desktop</b>Our wallpaper, our panel, and a single Arabic-Indic clock on Cairo time.</figcaption></figure>
<figure><img src="img/sakhr-install.jpg" alt="The installer's final page"><figcaption><b>The end of the install</b>The final page of the installer, after a full walk on a blank disk at 1280x800.</figcaption></figure>
</div>

<h2 id="download">Download v0.1.0-pre</h2>

<div class="rel">
<h3>Home edition — 64-bit</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">SakhrOS-v0.1.0-pre-amd64.iso · 1.21 GiB (1,295,843,328 bytes) · Debian 13, Plasma 6</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/SakhrOS/releases/download/v0.1.0-pre/SakhrOS-v0.1.0-pre-amd64.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/SakhrOS/releases/tag/v0.1.0-pre">Release notes</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>14c1520dbb86a875385548f9e11e44ea373e66a86f4d442e981b08f8ec90e8c2</code>
</div>

<div class="note">Check the checksum before you write the image: <code>sha256sum SakhrOS-v0.1.0-pre-amd64.iso</code> on Linux, <code>certutil -hashfile &lt;file&gt; SHA256</code> on Windows. Compare it with the line above.</div>

<h2 id="light">The light edition — for old machines</h2>
<p>Debian 12 on 32-bit x86 with XFCE in the same identity: the palm on the Arabic calligraphy, the panel at the bottom edge, one clock in Arabic-Indic digits on Cairo time, and the SiS 330 display driver included so an old laptop screen works from the first boot. The installer is Calamares in Arabic, and the image carries Synaptic as an Arabic package manager.</p>
<div class="rel">
<h3>Light edition — 32-bit</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">SakhrOS-light-i386.hybrid.iso · 763 MiB (800,063,488 bytes) · Debian 12, XFCE</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/SakhrOS/releases/download/v0.1.0-pre-light-2/SakhrOS-light-i386.hybrid.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/SakhrOS/releases/tag/v0.1.0-pre-light-2">Release notes</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>4281d9590f26b8b30abd76324f80a94c870513169501a696ffa755369b58dc20</code>
<p style="font-size:13px;color:#9db3a8">New in this build: Evince opens a PDF when you double-click it, six menu entries that read English now read Arabic, Synaptic's own "Close" and "Architecture" are Arabic, VLC is set to Xv so video plays on a Pentium 4, and a menu entry called <b>Graphics Report</b> prints three lines about the display for you to photograph.</p>
<p style="font-size:13px;color:#9db3a8;margin:10px 0 0">Also on archive.org: <a href="https://archive.org/details/antarlinuxos-light-0-1-0-pre-2">antarlinuxos-light-0-1-0-pre-2</a></p>
</div>
<div class="two">
  <div class="card"><h3>Verified, with frames</h3><p>The image boots to the desktop at 1280x800 under emulation and the installer starts by itself. The keyboard page opens on Arabic (QWERTY) rather than the French row, and the summary names the layout once. The screen stays awake with nothing touched for thirteen minutes. The installed system carries <code>us,ara</code> with <code>grp:alt_shift_toggle</code> in <code>/etc/default/keyboard</code> and in <code>00-keyboard.conf</code>, read from the installed disk itself. Installed size 2.53 GiB. On a 768 MiB machine: 486 MiB used at rest, 524 MiB with Synaptic open. Synaptic installed a package through its own window.</p></div>
  <div class="card"><h3>Not verified</h3><p>Real hardware: everything above ran under QEMU with software rendering. Booting on a machine with less than 768 MB of RAM. The percentage and package count on the install page use Latin digits while the rest of the page is Arabic-Indic; that is limitation 22 in the repository's <code>docs/limitations.md</code>, kept deliberately.</p></div>
</div>
<p style="font-size:13px;color:#9db3a8">The machine this edition is for: a Pentium 4-class processor, about 768 MB of RAM, a SiS 330 or similar graphics chip with no usable GPU compositing, and 5 GiB of disk at least. If your machine has more than that, the home edition is the better fit.</p>
<p style="font-size:13px;color:#9db3a8">Synaptic is a package manager, not a store: it lists every package Debian has, in columns. A store shaped like a store is its own piece of work after this release.</p>
<p style="font-size:13px;color:#9db3a8"><b>Not yet:</b> the installer is Arabic, but the keyboard page lists layouts and variants by the names XKB gives them (Albanian, Amharic, Arabic (QWERTY) ...), which are English. Those names are not in any translation catalogue; they come from <code>/usr/share/X11/xkb/rules/evdev.xml</code>, which has 984 descriptions and no Arabic. Making them Arabic means generating a full, consistent list with a reviewed glossary of the technical terms, and that is its own piece of work, tracked as <a href="https://github.com/Antar-linux-os/SakhrOS/issues/31">issue 31</a>.</p>

<h2>Previously: AntarLinuxOS 1.0.0</h2>
<p>The earlier product, AntarLinuxOS 1.0.0 on Alpine Linux with LXQt, is still available with its own checksums: <a href="https://archive.org/details/antarlinuxos-1.0.0">the release on archive.org</a>. The pages below describe that product unless they say otherwise.</p>

<h2>Read more</h2>
<ul>
<li><a href="install.html">How to install</a>: writing the USB, booting, the live session, the installer, first boot.</li>
<li><a href="https://github.com/Antar-linux-os/SakhrOS">The source, the issues and the release notes</a>.</li>
<li><a href="changelog.html">Changelog</a>, <a href="qa.html">QA checklist</a>, <a href="versioning.html">Versioning</a>, <a href="roadmap.html">Roadmap</a>.</li>
</ul>

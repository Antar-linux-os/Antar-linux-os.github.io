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

<h2>The light edition</h2>
<p>A second edition is being built for old machines: 32-bit Debian 12 with XFCE dressed in the same identity, the SiS 330 2D driver included so an old laptop screen works out of the box, and fewer applications (a browser, a video player, the essentials). It is not published yet; it goes out only after its own install walk passes on a machine shaped like the one it is for.</p>

<h2>Previously: AntarLinuxOS 1.0.0</h2>
<p>The earlier product, AntarLinuxOS 1.0.0 on Alpine Linux with LXQt, is still available with its own checksums: <a href="https://archive.org/details/antarlinuxos-1.0.0">the release on archive.org</a>. The pages below describe that product unless they say otherwise.</p>

<h2>Read more</h2>
<ul>
<li><a href="install.html">How to install</a>: writing the USB, booting, the live session, the installer, first boot.</li>
<li><a href="https://github.com/Antar-linux-os/SakhrOS">The source, the issues and the release notes</a>.</li>
<li><a href="changelog.html">Changelog</a>, <a href="qa.html">QA checklist</a>, <a href="versioning.html">Versioning</a>, <a href="roadmap.html">Roadmap</a>.</li>
</ul>

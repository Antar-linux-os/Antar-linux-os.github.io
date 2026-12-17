<h1>AntarLinuxOS — an Arabic desktop on Alpine Linux</h1>

<p style="font-size:19px;color:#cfe0d6">Alpine Linux 3.25 with LXQt, Arabic from the first boot: the session, the login screen and the wallpaper. The root filesystem is read from the image itself and every write goes to a small layer in memory, which is what makes it fit on old machines.</p>

<p><a class="btn primary" href="#download">Download AntarLinuxOS 1.0.0</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/AntarOS-">Source</a></p>

<p>From the published 32-bit image itself.</p>

<div class="shots">
<figure><img src="img/antar-desktop.jpg" width="960" height="540" alt="The Antar desktop: green Arabic calligraphy wallpaper, desktop icons on the right, and a bottom panel whose clock reads in Arabic-Indic digits"><figcaption><b>The desktop, as it boots</b>Captured from the published 32-bit image, running at 768 MB in a virtual machine.</figcaption></figure>
</div>

<div class="two">
  <div class="card"><h3>Verified on the published build</h3><p>Boots from the image to a full Arabic desktop inside a virtual machine. Memory with the desktop up and a window open: 236 MiB of 739 on the 32-bit build and 279 of 715 on the 64-bit, printed by the terminal inside the image itself. The application store installs from Alpine's official repositories; the store's own window confirmed a package installed and verified.</p></div>
  <div class="card"><h3>Not verified</h3><p>Real hardware. Every run above was inside QEMU. There is no measurement of it on the machine it is meant for.</p></div>
</div>

<h2 id="download">Download AntarLinuxOS 1.0.0</h2>

<div class="rel">
<h3>32-bit — old machines, including a Pentium 4</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">antarlinuxos-3.25-x86.iso · 1.81 GiB (1,940,455,424 bytes) · Alpine 3.25, LXQt</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/AntarOS-/releases/download/build-29/antarlinuxos-3.25-x86.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/AntarOS-/releases/tag/build-29">Release notes</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>14b1a8f9b411cd4605124af914e9e799972a83530eb1e82d7f6004b4279672ac</code>
</div>

<div class="rel">
<h3>64-bit</h3>
<p style="color:#9db3a8;font-size:14px;margin:0 0 12px">antarlinuxos-3.25-x86_64.iso · 1.98 GiB (2,128,625,664 bytes) · Alpine 3.25, LXQt</p>
<p><a class="btn primary" href="https://github.com/Antar-linux-os/AntarOS-/releases/download/build-30/antarlinuxos-3.25-x86_64.iso">Direct download</a> &nbsp; <a class="btn ghost" href="https://github.com/Antar-linux-os/AntarOS-/releases/tag/build-30">Release notes</a></p>
<p style="font-size:13px;color:#9db3a8;margin:12px 0 4px">SHA-256</p>
<code>badd98394a48ed533746cc63dfcfb8ceb4d65c988d8b8a9d8c28c39b5c55ae10</code>
</div>

<div class="note">Each release also carries its own <code>SHA256SUMS.txt</code> next to the ISO. Check the file after downloading: <code>sha256sum -c SHA256SUMS.txt</code> on Linux, <code>certutil -hashfile &lt;file&gt; SHA256</code> on Windows.</div>

<h2>The next Antar edition</h2>
<p>It is in progress and not published: there is no image to hand to anyone yet, and this page will not offer one until there is. The source and the checklists are in <a href="https://github.com/Antar-linux-os/AntarOS-">the AntarOS repository</a>.</p>

<h2>Where Sakhr fits</h2>
<p>Antar is the Alpine project, for the oldest machines. The Debian project is <a href="sakhr.html">SakhrOS</a>, the fuller desktop with the walked installer.</p>

<h1>How to install</h1>
<p>The whole path from the ISO file to a system on the disk, as 1.0.0 actually behaves.</p>

<div class="note">There is no <code>INSTALL.md</code> in the repository. This page is the install guide; if you came looking for a file by that name, it does not exist.</div>

<div class="steps">
<div class="step"><h3>1. Write the image to a USB stick</h3><p>The file is a hybrid image and is written as it is. On Windows use Rufus or balenaEtcher: pick the ISO, pick the stick, write. On Linux use <code>dd if=antarlinuxos-3.25-x86_64.iso of=/dev/sdX bs=4M status=progress</code> after checking that <code>sdX</code> is really the stick, or copy the file onto a Ventoy stick. Writing erases the whole stick.</p></div>
<div class="step"><h3>2. Boot from it</h3><p>Restart and open the boot menu (usually F12, F9 or Esc at power on) and choose the stick. If the old system starts instead, set USB first in the firmware settings.</p></div>
<div class="step"><h3>3. The live session</h3><p>The image boots to a full desktop without touching the disk. The account is <b>antar</b> and it is set to log in automatically. Try the network, the browser, the files. Nothing is kept after a restart.</p></div>
<div class="step"><h3>4. Install to the disk</h3><p>The desktop carries an <b>Install</b> icon. It asks for administrator rights, then copies the system to the disk through Alpine's own <code>setup-disk</code>, and asks you to set the administrator password. The disk you choose is erased.</p></div>
<div class="step"><h3>5. First boot from the disk</h3><p>Remove the stick and restart. The system boots from the disk with the same desktop and the same account, and the packages it needs are on the disc itself, so the install needs no internet.</p></div>
</div>

<div class="note">The installer erases the whole disk you pick. Check which disk you selected before you confirm; there is no undo.</div>

<h2>If it does not boot</h2>
<ul>
<li><b>A very old graphics card.</b> Choose <b>safe graphics (VESA)</b> in the boot menu. It uses the VESA driver instead of the kernel's mode setting, which is what old cards need. In our tests the system came up on the vesa driver inside the virtual machine.</li>
<li><b>No boot menu appears.</b> That was a real defect before 1.0.0: syslinux drew no menu without its <code>menu.c32</code> module. It is fixed in 1.0.0, and the build now fails if the module or the menu line is missing from the image.</li>
<li><b>The install icon or the store does nothing.</b> That was also a real defect before 1.0.0: <code>doas</code> and <code>sudo</code> had lost their setuid bit during the image build. Fixed in 1.0.0, and the build now refuses to produce an image where either bit is missing.</li>
</ul>
<p><a href="boot.html">The full boot advice, item by item</a>, including which outside suggestions we already do and which are wrong for this project.</p>

<h2>What 1.0.0 does and does not do</h2>
<ul>
<li>It installs a complete desktop from the disc with <b>no network</b>. That offline install is the property the release exists to prove.</li>
<li>It erases the whole disk it is given. Installing beside another system, and dual boot, are not offered.</li>
<li>Every test so far ran inside a virtual machine. Real hardware, sound and wireless have no test behind them yet.</li>
<li>The 64-bit edition carries the <code>latest</code> label; the 32-bit one does not.</li>
</ul>

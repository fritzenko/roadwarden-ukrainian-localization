// Інсталятор української локалізації Roadwarden.
// Додає до теки гри game\ukrainian.rpy і game\tl\ukrainian\*.json. Файлів самої гри та збережень не змінює.
// Без вікна: Setup.exe /install "тека гри"   або   Setup.exe /remove "тека гри"   (код виходу 0 - вдалося)
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Text.RegularExpressions;
using System.Windows.Forms;
using Microsoft.Win32;

[assembly: AssemblyTitle("Roadwarden українською")]
[assembly: AssemblyProduct("Неофіційна українська локалізація Roadwarden")]
[assembly: AssemblyVersion("1.0.0.0")]

public static class Mod
{
    // Тека, у якій лежить Roadwarden.exe, або null. Приймає також саму теку game.
    public static string GameFolder(string path)
    {
        if (string.IsNullOrWhiteSpace(path)) return null;
        try { path = Path.GetFullPath(path.Trim().Trim('"')); } catch (Exception) { return null; }
        foreach (string p in new[] { path, Path.GetDirectoryName(path.TrimEnd('\\', '/')) })
            if (p != null && File.Exists(Path.Combine(p, "Roadwarden.exe")) && Directory.Exists(Path.Combine(p, "game"))) return p;
        return null;
    }

    public static string FindInSteam()
    {
        var steam = new List<string>();
        foreach (string[] k in new[] {
            new[] { @"HKEY_CURRENT_USER\Software\Valve\Steam", "SteamPath" },
            new[] { @"HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath" },
            new[] { @"HKEY_LOCAL_MACHINE\SOFTWARE\Valve\Steam", "InstallPath" } })
        {
            string s = Registry.GetValue(k[0], k[1], null) as string;
            if (!string.IsNullOrEmpty(s)) steam.Add(s.Replace('/', '\\'));
        }
        steam.Add(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), "Steam"));
        var libs = new List<string>(steam);
        foreach (string s in steam)
        {
            string vdf = Path.Combine(s, @"steamapps\libraryfolders.vdf");
            if (!File.Exists(vdf)) continue;
            foreach (Match m in Regex.Matches(File.ReadAllText(vdf), "\"path\"\\s+\"([^\"]+)\"")) libs.Add(m.Groups[1].Value.Replace(@"\\", @"\"));
        }
        foreach (string l in libs)
        {
            string g = GameFolder(Path.Combine(l, @"steamapps\common\Roadwarden"));
            if (g != null) return g;
        }
        return null;
    }

    public static bool Installed(string root) { return File.Exists(Path.Combine(root, @"game\ukrainian.rpy")); }

    public static bool Running(string root)
    {
        foreach (Process p in Process.GetProcesses())
        {
            if (!p.ProcessName.StartsWith("Roadwarden", StringComparison.OrdinalIgnoreCase)) continue;
            try { if (p.MainModule.FileName.StartsWith(root, StringComparison.OrdinalIgnoreCase) && p.Id != Process.GetCurrentProcess().Id) return true; }
            catch (Exception) { }
        }
        return false;
    }

    public static void Install(string root)
    {
        using (Stream s = Assembly.GetExecutingAssembly().GetManifestResourceStream("mod.zip"))
        using (var zip = new ZipArchive(s, ZipArchiveMode.Read))
        {
            Remove(root);   // прибрати файли попередньої версії
            foreach (ZipArchiveEntry e in zip.Entries)
            {
                if (e.FullName.EndsWith("/")) continue;
                string to = Path.Combine(root, e.FullName.Replace('/', '\\'));
                Directory.CreateDirectory(Path.GetDirectoryName(to));
                using (Stream a = e.Open()) using (Stream b = File.Create(to)) a.CopyTo(b);
            }
        }
    }

    // Видаляє лише файли локалізації.
    public static void Remove(string root)
    {
        string game = Path.Combine(root, "game"), tl = Path.Combine(game, @"tl\ukrainian");
        File.Delete(Path.Combine(game, "ukrainian.rpy"));
        File.Delete(Path.Combine(game, "ukrainian.rpyc"));
        if (!Directory.Exists(tl)) return;
        foreach (string f in Directory.GetFiles(tl, "*.json")) File.Delete(f);
        if (Directory.GetFileSystemEntries(tl).Length == 0) Directory.Delete(tl);
    }
}

public class SetupForm : Form
{
    readonly TextBox path = new TextBox();
    readonly Label state = new Label();
    readonly Button install = new Button(), remove = new Button();

    public SetupForm(string found)
    {
        AutoScaleDimensions = new SizeF(96, 96); AutoScaleMode = AutoScaleMode.Dpi;
        Text = "Roadwarden українською"; Font = new Font("Segoe UI", 9.75f);
        ClientSize = new Size(560, 292); FormBorderStyle = FormBorderStyle.FixedSingle; MaximizeBox = false;
        StartPosition = FormStartPosition.CenterScreen; BackColor = Color.White;

        Add(new Label { Text = "Roadwarden українською", Font = new Font("Segoe UI Semibold", 16f) }, 20, 16, 520, 34);
        Add(new Label { Text = "Неофіційна локалізація. Потрібна сама гра: інсталятор лише додає переклад до її теки, а файлів гри та збережень не змінює." }, 22, 54, 516, 42);
        Add(new Label { Text = "Тека гри (та, де лежить Roadwarden.exe):" }, 22, 108, 516, 20);
        Add(path, 24, 131, 410, 26);
        var browse = new Button { Text = "Огляд…" };
        Add(browse, 442, 129, 96, 29);
        Add(state, 22, 166, 516, 42);
        install.Text = "Встановити"; install.Font = new Font("Segoe UI Semibold", 9.75f); Add(install, 24, 222, 170, 38);
        remove.Text = "Видалити переклад"; Add(remove, 204, 222, 170, 38);
        var close = new Button { Text = "Закрити" }; Add(close, 442, 222, 96, 38);

        AcceptButton = install; CancelButton = close;
        path.TextChanged += delegate { Check(); };
        browse.Click += delegate { Browse(); };
        install.Click += delegate { Do(true); };
        remove.Click += delegate { Do(false); };
        close.Click += delegate { Close(); };
        path.Text = found ?? "";
        Check();
    }

    void Add(Control c, int x, int y, int w, int h) { c.SetBounds(x, y, w, h); Controls.Add(c); }

    void Say(string text, Color color) { state.Text = text; state.ForeColor = color; }

    void Check()
    {
        string root = Mod.GameFolder(path.Text);
        bool has = root != null && Mod.Installed(root);
        install.Enabled = root != null; remove.Enabled = has;
        install.Text = has ? "Оновити" : "Встановити";
        if (root == null) Say(path.Text == "" ? "Гру не знайдено автоматично. Вкажіть її теку кнопкою «Огляд…»." : "У цій теці немає Roadwarden.exe.", Color.Firebrick);
        else Say(has ? "Гру знайдено, переклад уже встановлено." : "Гру знайдено, можна встановлювати.", Color.DimGray);
    }

    void Browse()
    {
        using (var d = new FolderBrowserDialog { Description = "Виберіть теку, у якій лежить Roadwarden.exe", ShowNewFolderButton = false })
        {
            string root = Mod.GameFolder(path.Text);
            if (root != null) d.SelectedPath = root;
            if (d.ShowDialog(this) == DialogResult.OK) path.Text = d.SelectedPath;
        }
    }

    void Do(bool add)
    {
        string root = Mod.GameFolder(path.Text);
        if (root == null) { Check(); return; }
        if (Mod.Running(root)) { Say("Гру зараз запущено. Збережіться, закрийте її й спробуйте ще раз.", Color.Firebrick); return; }
        try
        {
            Cursor = Cursors.WaitCursor;
            if (add) Mod.Install(root); else Mod.Remove(root);
            Check();
            Say(add ? "Готово! Запускайте гру. Мову та стать героя можна змінити на екрані «Параметри»." : "Переклад видалено, гра знову англійською.", Color.DarkGreen);
        }
        catch (Exception e)
        {
            Check();
            Say((e is UnauthorizedAccessException ? "Windows не дозволяє писати до цієї теки. Запустіть інсталятор від імені адміністратора. " : "Не вдалося: ") + e.Message, Color.Firebrick);
        }
        finally { Cursor = Cursors.Default; }
    }
}

public static class Program
{
    [STAThread]
    public static int Main(string[] args)
    {
        if (args.Length == 2 && (args[0] == "/install" || args[0] == "/remove"))
        {
            string root = Mod.GameFolder(args[1]);
            if (root == null) return 2;
            if (Mod.Running(root)) return 3;
            try { if (args[0] == "/install") Mod.Install(root); else Mod.Remove(root); return 0; }
            catch (Exception) { return 1; }
        }
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        Application.Run(new SetupForm(Mod.FindInSteam()));
        return 0;
    }
}

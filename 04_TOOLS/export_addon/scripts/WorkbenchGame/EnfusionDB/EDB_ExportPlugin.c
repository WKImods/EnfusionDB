#ifdef WORKBENCH
//! Copies vanilla files of your own installation into the profile folder, through the official Workbench script API.
//! Started without a window by 04_TOOLS/update_db.py, which writes the job file first.
//!
//! Job lines:  list            write the list of all files with their sizes and of all registered resources
//!             ext <.ext>      copy all files with this extension
//!             all             copy everything
//!             file <addon>:<path>   copy one file
//!
//! The Workbench asks in the window "Script Authorization Required" whether this script may search and copy files.
//! That is its protection against foreign scripts. The person at the computer answers it, never a tool.
[WorkbenchPluginAttribute(name: "EnfusionDB Export", description: "Is started by 04_TOOLS/update_db.py", category: "EnfusionDB", wbModules: { "ResourceManager" })]
class EDB_ExportPlugin : WorkbenchPlugin
{
	protected static const string JOB = "$profile:edb_job.txt";
	protected static const string REPORT = "$profile:edb_report.txt";
	protected static const string FILES = "$profile:edb_files.tsv";
	protected static const string RESOURCES = "$profile:edb_resources.tsv";
	protected static const string OUT = "$profile:out/";

	// The game comes first: its spelling of a folder (UI, Configs) wins over the one of the engine (ui, configs)
	protected static const ref array<string> ADDONS = { "ArmaReforger", "core" };

	protected ref array<string> m_aFound = {};
	protected ref array<string> m_aTops = {};
	protected ref set<string> m_sTopsLower = new set<string>();
	protected ref set<string> m_sFolders = new set<string>();
	protected ref FileHandle m_Report;
	protected ref FileHandle m_Resources;
	protected string m_sAddon;
	protected int m_iCopied;
	protected int m_iFailed;

	//------------------------------------------------------------------------------------------------
	override void Run()
	{
		Workbench.Dialog("EnfusionDB Export", "Close the Workbench and run: python 04_TOOLS/update_db.py");
	}

	//------------------------------------------------------------------------------------------------
	override void RunCommandline()
	{
		m_Report = FileIO.OpenFile(REPORT, FileMode.WRITE);
		if (!m_Report)
		{
			Workbench.Exit(2);
			return;
		}

		bool done = Work();
		m_Report.WriteLine("copied\t" + m_iCopied);
		m_Report.WriteLine("failed\t" + m_iFailed);
		if (done)
			m_Report.WriteLine("done");

		m_Report.Close();
		if (done)
			Workbench.Exit(0);
		else
			Workbench.Exit(1);
	}

	//------------------------------------------------------------------------------------------------
	protected bool Work()
	{
		FileHandle job = FileIO.OpenFile(JOB, FileMode.READ);
		if (!job)
			return Problem("no job file");

		bool list, all;
		array<string> extensions = {};
		array<string> single = {};
		string line;
		while (job.ReadLine(line) >= 0)
		{
			line.TrimInPlace();
			if (line == "list")
				list = true;
			else if (line == "all")
				all = true;
			else if (line.StartsWith("ext ."))
				extensions.Insert(line.Substring(4, line.Length() - 4));
			else if (line.StartsWith("file "))
				single.Insert(line.Substring(5, line.Length() - 5));
			else if (!line.IsEmpty())
				return Problem("unknown job line " + line);
		}
		job.Close();

		foreach (string file : single)
		{
			if (!IsAllowed(file))
				return Problem("path not allowed " + file);

			Copy("$" + file);
		}

		if (!list && !all && extensions.IsEmpty())
			return true;

		FileHandle files;
		if (list)
		{
			files = FileIO.OpenFile(FILES, FileMode.WRITE);
			m_Resources = FileIO.OpenFile(RESOURCES, FileMode.WRITE);
			if (!files || !m_Resources)
				return Problem("cannot write the file list");
		}

		foreach (string addon : ADDONS)
		{
			if (!FindTopFolders(addon))
				return Problem("no resources found in " + addon);

			foreach (string top : m_aTops)
			{
				if (list && !List(addon, top, files))
					return false;

				if (all && !CopyAll(addon, top, ""))
					return false;

				if (all)
					continue;

				foreach (string extension : extensions)
				{
					if (!CopyAll(addon, top, extension))
						return false;
				}
			}
		}

		if (files)
			files.Close();

		if (m_Resources)
			m_Resources.Close();

		return true;
	}

	//------------------------------------------------------------------------------------------------
	protected bool Problem(string text)
	{
		m_Report.WriteLine("error\t" + text);
		return false;
	}

	//------------------------------------------------------------------------------------------------
	//! <addon>:<folder>/<something>, with a known addon and nothing that leads out of it.
	//! Important: FindFiles with an empty or foreign root searches the whole drive
	protected bool IsAllowed(string path)
	{
		foreach (string addon : ADDONS)
		{
			string prefix = addon + ":";
			if (!path.StartsWith(prefix))
				continue;

			string rest = path.Substring(prefix.Length(), path.Length() - prefix.Length());
			return rest.IndexOf("/") > 0 && !rest.Contains("..") && !rest.Contains(":") && !rest.Contains("\\");
		}

		return false;
	}

	//------------------------------------------------------------------------------------------------
	protected bool Find(string addon, string top, string extension)
	{
		m_aFound.Clear();
		string root = addon + ":" + top + "/";
		if (top.IsEmpty() || !IsAllowed(root))
			return Problem("folder not allowed " + root);

		FileIO.FindFiles(OnFile, "$" + root, extension);
		return true;
	}

	//------------------------------------------------------------------------------------------------
	protected void OnFile(string fileName, FileAttribute attributes = 0, string filesystem = string.Empty)
	{
		m_aFound.Insert(fileName);
	}

	//------------------------------------------------------------------------------------------------
	//! The engine lists nothing for the root of an addon, so the top folders come from the registered resources
	protected bool FindTopFolders(string addon)
	{
		m_aTops.Clear();
		m_sTopsLower.Clear();
		m_sAddon = addon;
		SearchResourcesFilter filter = new SearchResourcesFilter();
		filter.rootPath = "$" + addon + ":";
		ResourceDatabase.SearchResources(filter, OnResource);
		if (m_aTops.IsEmpty())
			return false;

		AddTop("scripts");
		return true;
	}

	//------------------------------------------------------------------------------------------------
	protected void OnResource(ResourceName resource, string file)
	{
		string prefix = "$" + m_sAddon + ":";
		if (!file.StartsWith(prefix))
			return;

		string path = file.Substring(prefix.Length(), file.Length() - prefix.Length());
		int slash = path.IndexOf("/");
		if (slash > 0)
			AddTop(path.Substring(0, slash));

		if (m_Resources)
			m_Resources.WriteLine(m_sAddon + "\t" + path + "\t" + resource);
	}

	//------------------------------------------------------------------------------------------------
	protected void AddTop(string top)
	{
		string lower = top;
		lower.ToLower();
		if (m_sTopsLower.Contains(lower))
			return;

		m_sTopsLower.Insert(lower);
		m_aTops.Insert(top);
	}

	//------------------------------------------------------------------------------------------------
	protected bool List(string addon, string top, notnull FileHandle files)
	{
		if (!Find(addon, top, ""))
			return false;

		string prefix = "$" + addon + ":";
		foreach (string file : m_aFound)
		{
			if (!file.StartsWith(prefix))
				continue;

			int size = -1; // stays so for folders, the search without an extension finds them too
			FileHandle handle = FileIO.OpenFile(file, FileMode.READ);
			if (handle)
			{
				size = handle.GetLength();
				handle.Close();
			}

			files.WriteLine(addon + "\t" + file.Substring(prefix.Length(), file.Length() - prefix.Length()) + "\t" + size);
		}

		return true;
	}

	//------------------------------------------------------------------------------------------------
	protected bool CopyAll(string addon, string top, string extension)
	{
		if (!Find(addon, top, extension))
			return false;

		string prefix = "$" + addon + ":";
		foreach (string file : m_aFound)
		{
			if (file.StartsWith(prefix))
				Copy(file);
		}

		return true;
	}

	//------------------------------------------------------------------------------------------------
	protected void Copy(string source)
	{
		int colon = source.IndexOf(":");
		string target = OUT + source.Substring(colon + 1, source.Length() - colon - 1);
		if (FileIO.FileExists(target))
			return; // a few files exist in both addons, the one of the game counts

		string folder = FilePath.StripFileName(target);
		if (!m_sFolders.Contains(folder))
		{
			FileIO.MakeDirectory(folder);
			m_sFolders.Insert(folder);
		}

		if (FileIO.CopyFile(source, target))
		{
			m_iCopied++;
			return;
		}

		m_iFailed++;
		m_Report.WriteLine("not copied\t" + source);
	}
}
#endif

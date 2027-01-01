# Bohemia Interactive — Terms & Rules (summary for this project)

> **Not legal advice.** This is a good-faith, plain-language summary of Bohemia Interactive's
> published terms as they apply to a **local, personal, non-commercial** Arma Reforger / Enfusion
> reference database. It paraphrases the official documents (it does not reproduce them) and links
> to the authoritative sources — always defer to the originals. Last reviewed **2027-01-01**: the Game Content Usage
> Rules (their version of 21 August 2026) and the two EULAs. The other documents: 2026-08-03.

**This project is not affiliated with or authorized by Bohemia Interactive a.s.** *Arma Reforger*,
*Enfusion*, and all related game content are the property of **Bohemia Interactive a.s.** (Czech
Republic). Their terms are governed by Czech law.

---

## Official sources (read these — they govern)

| Document | URL |
|---|---|
| Arma Reforger **Tools** EULA | https://store.steampowered.com/eula/1874910_eula_1 |
| Arma Reforger **Game** EULA | https://store.steampowered.com/eula/1874880_eula_1 · https://reforger.armaplatform.com/eula |
| **Game Content Usage Rules** | https://www.bohemia.net/community/game-content-usage-rules |
| EULA **FAQ** (modder-facing) | https://reforger.armaplatform.com/news/eula-faq |
| **Licenses** (APL family) | https://www.bohemia.net/community/licenses |
| Workshop Terms | https://reforger.armaplatform.com/workshop-terms |

---

## The binding rules that matter here

1. **Non-commercial only.** The tools, the game content, and anything you make with them may be used
   for non-commercial, entertainment/recreation purposes only. *"you may NOT create any mods for
   commercial purposes using our game, Tools, or Workshop."* Voluntary donations **without any
   counter-value** are allowed; access may never be gated behind payment.

2. **Do not redistribute extracted game files.** *"Do not redistribute our games or any files
   extracted from it."* Publishing or hosting extracted vanilla content publicly is not allowed.
   Mirroring **unmodified official** patches/demos is the only redistribution that is tolerated.

3. **Do not reverse-engineer/hack to access content.** *"You may not reverse engineer or hack our
   games to access the content"* and *"You are not allowed to hack, modify or reverse engineer the
   software or any software files, its data or network Services."* The **intended** way to read
   vanilla content is the **official Enfusion Workbench** (Resource Manager / Script Editor), which
   Bohemia provides expressly for modding.

4. **Own tools are free only without Bohemia's property.** You may develop your own content, tools, plug-ins and
   services, even for commercial use, *"as long as it is your original creation, without using the content, tool or
   any other intellectual property of Bohemia Interactive."* **This project does not meet that condition:** it starts the
   official Workbench and works with files of the game. So it cannot rely on this rule, and above all not on its
   commercial part. What applies instead are the EULAs of the game and of the Tools: non-commercial use, to make
   content for Bohemia's games.

5. **Reference vanilla content as a dependency — don't copy it.** Mods should depend on vanilla
   resources (by GUID/path) rather than bundle copies of them.

6. **No implied affiliation.** Don't use Bohemia's logos/marks to look official; include a
   disclaimer (see top of this file) if you reference their trademarks.

---

## ALLOWED vs PROHIBITED (for a project like this)

| ✅ Allowed | ❌ Prohibited |
|---|---|
| Reading/learning from vanilla content **you own**, locally, for reference | Redistributing or publicly hosting any extracted vanilla file or source |
| Building tools/indexes/metadata over your local install for **non-commercial** modding | Any commercial use of vanilla content, the tools, or generated output |
| Generating **original** derivative output (skeletons that *inherit* vanilla bases, docs, plans) | Bundling vanilla content into a distributable (e.g. shipping it inside an .exe) |
| Depending on vanilla resources by GUID/path in your own mods | Reverse-engineering/hacking to access content, such as reading `.pak` archives or decoding compiled files; distributing such tools |
| Accepting **voluntary** donations with unrestricted access | Gating access/gameplay behind payment; selling in-game items |
| Using the **official Workbench** and **APL sample data** as content sources | Implying official Bohemia affiliation |

---

## What the rules do not answer

- **AI assistants.** Neither the Game Content Usage Rules nor the two EULAs mention them. A cloud assistant that reads vanilla source text
  sends it to its provider. Whether that counts as redistribution is open, so this project does not do it by default.
- **Which tools count as reverse engineering.** The documents name no examples. This project stays on the safe side: the official Workbench
  copies the files, and no tool opens archives or compiled files.

If you need certainty, ask Bohemia Interactive.

---

## Official content licenses (APL family)

Bohemia also **provides official sample files and data** to the community under these licenses —
a legitimate, sanctioned way to obtain vanilla-style content for reference or as a dependency:

| License | Permits | Notes |
|---|---|---|
| **APL** | modify + share, **non-commercial** | Arma only; may not port to non-Arma games |
| **APL-SA** (Share Alike) | modify + share, non-commercial | derivatives must use the same license |
| **APL-ND** (No Derivatives) | share, non-commercial | **no modifications** may be distributed |
| **ADPL-SA** | modify + share, non-commercial | Arma **and** DayZ; share-alike |

Sample assets/data provided by Bohemia are released under the above. This project stays
**non-commercial** and **does not redistribute** any of it, so it remains within these terms.

---

See **[COMPLIANCE.md](COMPLIANCE.md)** for exactly how each part of this database maps to these
rules and how compliance is enforced in code.

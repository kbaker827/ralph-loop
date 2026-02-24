---
name: ralph-loop
description: Continuous improvement loop for coding workflows. Analyzes completed coding sessions, extracts reusable patterns, and auto-generates or updates OpenClaw skills. Monitors workspace for repetitive tasks and suggests skill creation. Use when finishing coding projects, after creating multiple similar scripts, when noticing repetitive patterns, or to maintain and evolve your OpenClaw skill library automatically.
---

# Ralph Loop - Continuous Coding Improvement

**The Ralph Loop is a feedback cycle that turns your coding work into reusable OpenClaw skills.**

Named after the concept of continuous feedback and iteration, this skill helps you:
1. **Analyze** completed coding sessions
2. **Extract** reusable patterns and workflows
3. **Generate** new skills or update existing ones
4. **Iterate** on your skill library over time

## What It Does

- 📊 **Scans your workspace** for recent coding activity
- 🔍 **Identifies patterns** in scripts, tools, and workflows
- 🏭 **Generates skills** from repetitive or complex tasks
- 📝 **Updates existing skills** with new patterns
- 📈 **Tracks your skill evolution** over time

## When to Use

### After Completing Projects
Run Ralph Loop after finishing coding work to capture reusable components:
```
"Ralph this project - extract any skill-worthy patterns"
```

### When You Notice Repetition
If you find yourself writing similar code multiple times:
```
"Ralph Loop: I've created 3 similar GUI tools, make a skill template"
```

### Regular Maintenance
Periodically review and update your skill library:
```
"Run Ralph Loop on all my recent work"
```

### Skill Improvement
When an existing skill needs enhancement:
```
"Ralph Loop: update the gui-generator skill with new patterns from my last 3 projects"
```

## Workflow

### Step 1: Analyze Recent Work
The Ralph Loop scans for:
- Recently modified scripts (Python, PowerShell, Bash)
- New GitHub repositories created
- Repetitive file patterns
- Common imports and dependencies

### Step 2: Pattern Detection
Identifies:
- Boilerplate code that appears multiple times
- Common utility functions
- Similar project structures
- Repeated workflows

### Step 3: Skill Generation
Creates or updates skills for:
- **Script templates** (GUI apps, CLI tools, API clients)
- **Workflow automations** (GitHub publishing, file organization)
- **Utility collections** (common functions, helpers)
- **Project starters** (boilerplate with best practices)

### Step 4: Documentation
Generates:
- SKILL.md with proper triggers
- README.md for GitHub
- Usage examples
- Integration notes

## Usage Examples

### Example 1: Extract GUI Template Skill
```
"Ralph Loop: I've created 5 Python GUI apps recently. 
Analyze them and create a gui-template skill that includes:
- Common tkinter patterns
- Progress bar implementations
- Logging setup
- Error handling
- Window management"
```

### Example 2: Update Existing Skill
```
"Ralph Loop: Look at my recent PowerShell-to-Python conversions.
Update the powershell-converter skill with new patterns I've been using."
```

### Example 3: Create Utility Skill
```
"Ralph Loop: Scan my scripts folder and create a utilities skill
with common functions I keep rewriting - file operations, 
registry access, process management, etc."
```

### Example 4: Full Library Review
```
"Ralph Loop: Full analysis of all my recent work in ~/workspace
Identify skill opportunities, update existing skills, and 
suggest what's missing from my toolkit."
```

## Pattern Categories

### Code Patterns
- **GUI Templates** - tkinter, PyQt, web frameworks
- **CLI Patterns** - argument parsing, progress bars, colored output
- **API Clients** - authentication, retries, error handling
- **File Processors** - batch operations, format conversions
- **System Tools** - Windows/macOS/Linux utilities

### Workflow Patterns
- **Git Automation** - commit, push, release workflows
- **Project Scaffolding** - new project setup
- **Testing Patterns** - unit tests, integration tests
- **CI/CD Templates** - GitHub Actions, deployment scripts

### Documentation Patterns
- **README Templates** - standard sections for different project types
- **Skill Documentation** - OpenClaw SKILL.md patterns
- **Changelog Generation** - automated release notes

## Output

The Ralph Loop produces:

1. **New Skills** in `~/workspace/skills/`
2. **Updated Skills** with new patterns
3. **Pattern Report** showing what was extracted
4. **Recommendations** for future improvements

## Integration with Workflow

### Post-Coding Ritual
After finishing work:
1. Commit your code
2. Run Ralph Loop
3. Review generated skills
4. Publish to GitHub

### Skill Maintenance Schedule
- **Daily**: Quick scan for obvious patterns
- **Weekly**: Review and consolidate similar skills
- **Monthly**: Full library audit and cleanup

## Tips for Best Results

### Help Ralph Loop Help You
- **Keep organized**: Skills are extracted from `~/workspace/skills/`
- **Comment your code**: Better comments = better skill documentation
- **Use consistent patterns**: Easier to detect and extract
- **Name things clearly**: Script names become skill names

### What Makes a Good Skill Candidate
- Used more than 2-3 times
- Contains reusable logic
- Has clear inputs/outputs
- Solves a specific problem
- Can be parameterized

### What to Skip
- One-off scripts
- Highly specific business logic
- Scripts tied to unique environment configs
- Code with hardcoded credentials

## Files and Structure

```
ralph-loop/
├── SKILL.md                          # This file
├── scripts/
│   ├── ralph_analyzer.py            # Main analysis engine
│   ├── pattern_detector.py          # Pattern extraction
│   └── skill_generator.py           # Skill creation
└── references/
    ├── common_patterns.md           # Known pattern library
    └── skill_templates.md           # SKILL.md templates
```

## Related Skills

- **skill-factory** - Generate skills from templates
- **github-skill-publisher** - Publish skills to GitHub
- **skill-detector** - Auto-detect skill opportunities

## Future Enhancements

Potential Ralph Loop improvements:
- AI-powered pattern suggestion
- Cross-skill dependency detection
- Automatic skill testing
- Community pattern sharing
- Skill usage analytics

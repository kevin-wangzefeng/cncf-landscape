# Find Archived CNCF Projects

This script analyzes the `landscape.yml` file to identify all CNCF (Cloud Native Computing Foundation) projects that have been archived.

## Understanding the Data Structure

The `landscape.yml` file uses a hierarchical YAML structure:

```yaml
landscape:
  - category:          # This key has a null value
    name: <category_name>
    subcategories:
      - subcategory:   # This key has a null value
        name: <subcategory_name>
        items:
          - item:      # This key has a null value
            name: <project_name>
            project: <status>  # e.g., "sandbox", "graduated", "incubating", "archived"
            crunchbase: <url>
            homepage_url: <url>
            repo_url: <url>
            # ... other fields
            extra:
              # Additional metadata
```

### Key Points About the Structure

1. **Null-valued keys**: Keys like `category:`, `subcategory:`, and `item:` have `null` values. The actual data appears at the same indentation level.

2. **Project status**: The `project` field indicates the maturity level:
   - `sandbox` - Early-stage projects
   - `incubating` - Projects showing significant adoption
   - `graduated` - Mature, production-ready projects
   - `archived` - Projects no longer actively maintained

3. **Crunchbase URL**: Each project has a `crunchbase` field that identifies the organization that owns/maintains it. CNCF projects use: `https://www.crunchbase.com/organization/cloud-native-computing-foundation`

## What the Script Does

The script finds all projects that match **both** criteria:
1. `crunchbase: https://www.crunchbase.com/organization/cloud-native-computing-foundation`
2. `project: archived`

## Usage

### Basic Usage

Run the script from the repository root:

```bash
python3 find_archived_cncf_projects.py
```

This will analyze `./landscape.yml` by default.

### Specify Custom Path

You can provide a different path to the landscape file:

```bash
python3 find_archived_cncf_projects.py /path/to/landscape.yml
```

## Output

The script produces two outputs:

### 1. Console Output

A formatted list of all archived CNCF projects with key details:

```
================================================================================
ARCHIVED CNCF PROJECTS
================================================================================

Total found: 25

1. DevStream
   Category: Provisioning / Automation & Configuration
   Homepage: https://www.devstream.io/
   Repository: https://github.com/devstream-io/devstream
   Accepted: 2022-06-17
   ...
```

### 2. JSON File

A machine-readable `archived_cncf_projects.json` file containing all project details:

```json
[
  {
    "name": "DevStream",
    "category": "Provisioning",
    "subcategory": "Automation & Configuration",
    "homepage_url": "https://www.devstream.io/",
    "repo_url": "https://github.com/devstream-io/devstream",
    "description": "",
    "crunchbase": "https://www.crunchbase.com/organization/cloud-native-computing-foundation",
    "project": "archived",
    "extra": {
      "lfx_slug": "devstream",
      "accepted": "2022-06-17",
      ...
    }
  },
  ...
]
```

## Requirements

- Python 3.6 or higher
- PyYAML library

Install requirements:

```bash
pip install pyyaml
```

## Current Results

As of the last run, the script identified **25 archived CNCF projects**:

- **Provisioning** (5 projects): DevStream, KubeDL, SuperEdge, Curiefense, Teller
- **Runtime** (4 projects): Curve, Krustlet, rkt, Keylime
- **Orchestration & Management** (8 projects): SMI, Keda HTTP Add-on, Virtual Kubelet, Tinkerbell, Serverless Workflow, Cloud Custodian, kube-vip, Hexa
- **App Definition and Development** (4 projects): Nocalhost, sealer, Brigade, Keptn
- **Observability and Analysis** (4 projects): Fonio, OpenMetrics, OpenTracing, Skooner

For detailed information about each project, see [docs/archived_cncf_projects.md](docs/archived_cncf_projects.md).

## Related Documentation

- [docs/archived_cncf_projects.md](docs/archived_cncf_projects.md) - Detailed documentation of all archived CNCF projects
- [landscape.yml](landscape.yml) - Source data file

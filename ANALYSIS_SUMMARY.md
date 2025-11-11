# Summary: Analysis of Archived CNCF Projects

## Task Completed

Successfully analyzed the `landscape.yml` file to understand its data structure and identify all CNCF projects that have been archived.

## Data Structure of landscape.yml

The `landscape.yml` file uses a hierarchical YAML structure with a unique convention:

```yaml
landscape:
  - category:          # ← This key has a null value
    name: Category Name
    subcategories:
      - subcategory:   # ← This key has a null value
        name: Subcategory Name
        items:
          - item:      # ← This key has a null value
            name: Project Name
            project: archived
            crunchbase: https://www.crunchbase.com/organization/...
            # ... other project fields
```

### Key Structural Features

1. **Marker Keys with Null Values**: The keys `category:`, `subcategory:`, and `item:` serve as structural markers with `null` values. The actual data appears at the same indentation level.

2. **Hierarchy**: 
   - **Top Level**: `landscape` (array of categories)
   - **Level 1**: Categories (e.g., "Provisioning", "Runtime")
   - **Level 2**: Subcategories (e.g., "Automation & Configuration")
   - **Level 3**: Items/Projects (individual projects with metadata)

3. **Project Metadata**: Each project contains:
   - `name`: Project name
   - `project`: Maturity status (sandbox/incubating/graduated/archived)
   - `crunchbase`: Organization URL
   - `homepage_url`, `repo_url`: Project links
   - `extra`: Additional metadata (acceptance date, archive date, DevStats, etc.)

## Findings: Archived CNCF Projects

### Query Criteria
Projects were identified that match **BOTH** conditions:
- `crunchbase: https://www.crunchbase.com/organization/cloud-native-computing-foundation`
- `project: archived`

### Results

**Total: 25 archived CNCF projects**

#### Distribution by Category

1. **Provisioning** (5 projects)
   - DevStream
   - KubeDL
   - SuperEdge
   - Curiefense
   - Teller

2. **Runtime** (4 projects)
   - Curve
   - Krustlet
   - rkt
   - Keylime

3. **Orchestration & Management** (8 projects)
   - Service Mesh Interface (SMI)
   - Keda HTTP Add-on
   - Virtual Kubelet
   - Tinkerbell
   - Serverless Workflow Specification
   - Cloud Custodian
   - kube-vip
   - Hexa

4. **App Definition and Development** (4 projects)
   - Nocalhost
   - sealer
   - Brigade
   - Keptn

5. **Observability and Analysis** (4 projects)
   - Fonio
   - OpenMetrics
   - OpenTracing
   - Skooner

#### Timeline Insights

- **First Archived**: rkt (August 16, 2019)
- **Most Recent**: Keptn (September 3, 2025)
- **Peak Archive Period**: 2024 (most projects archived)

#### Maturity Levels Before Archival

- **Sandbox**: 19 projects (76%)
- **Incubating**: 5 projects (20%)
- **Graduated**: 0 projects (0%)
- **Specifications**: 3 projects (12%)

Notable: No graduated projects have been archived, showing the stability of projects that reach full maturity.

#### Notable Archived Projects

1. **rkt** - First CNCF project to be archived (2019)
2. **OpenTracing** - Merged into OpenTelemetry project
3. **OpenMetrics** - Specification project
4. **Keptn** - Incubating project archived in 2025
5. **Virtual Kubelet** - Infrastructure project archived in 2024

## Deliverables Created

### 1. Python Analysis Script
**File**: `find_archived_cncf_projects.py`

A reusable Python script that:
- Parses the landscape.yml structure
- Identifies archived CNCF projects
- Outputs results to console and JSON file
- Can be run with custom file paths

### 2. Detailed Documentation
**File**: `docs/archived_cncf_projects.md`

Comprehensive documentation including:
- Complete list of all 25 projects
- Category and subcategory information
- Project descriptions
- Links (homepage, repository, DevStats, etc.)
- Acceptance and archive dates
- Additional metadata

### 3. JSON Output
**File**: `archived_cncf_projects.json`

Machine-readable structured data containing all project information for programmatic access.

### 4. Usage Guide
**File**: `ARCHIVED_PROJECTS_README.md`

User guide covering:
- Data structure explanation
- How to use the script
- Expected outputs
- Requirements and dependencies
- Summary of findings

## Technical Implementation

### Script Logic

```python
def find_archived_cncf_projects(landscape_data):
    for category in landscape_data['landscape']:
        category_name = category.get('name')
        for subcategory in category['subcategories']:
            subcategory_name = subcategory.get('name')
            for item in subcategory['items']:
                crunchbase = item.get('crunchbase', '')
                project_status = item.get('project', '')
                
                if (crunchbase == CNCF_CRUNCHBASE_URL and 
                    project_status == 'archived'):
                    # Collect project information
```

### Key Challenges Solved

1. **YAML Structure Parsing**: Correctly handled the unique structure where marker keys have null values
2. **Data Navigation**: Successfully traversed the nested hierarchy
3. **Filtering Logic**: Applied precise criteria to identify archived CNCF projects
4. **Output Formatting**: Created both human-readable and machine-readable outputs

## Usage

To regenerate the analysis:

```bash
python3 find_archived_cncf_projects.py landscape.yml
```

This will:
1. Parse the landscape.yml file
2. Identify all archived CNCF projects
3. Print results to console
4. Generate `archived_cncf_projects.json`

## Conclusion

The analysis successfully:
- ✅ Understood the unique data structure of landscape.yml
- ✅ Identified all 25 archived CNCF projects
- ✅ Documented findings comprehensively
- ✅ Created reusable tools for future analysis

The deliverables provide both technical documentation and user-friendly guides that can be used by anyone wanting to understand archived CNCF projects or perform similar analysis.

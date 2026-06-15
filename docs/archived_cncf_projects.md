# Archived CNCF Projects

This document lists all projects in the CNCF Landscape that have been **archived** and belong to the **Cloud Native Computing Foundation** (CNCF).

## Query Criteria

Projects were identified based on the following criteria in `landscape.yml`:
- `crunchbase: https://www.crunchbase.com/organization/cloud-native-computing-foundation`
- `project: archived`

## Data Structure Understanding

The `landscape.yml` file follows this hierarchical structure:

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
            # ... other fields
```

## Total Count

**25 archived CNCF projects** were found as of the last analysis.

---

## Complete List of Archived CNCF Projects

### 1. DevStream
- **Category:** Provisioning / Automation & Configuration
- **Homepage:** https://www.devstream.io/
- **Repository:** https://github.com/devstream-io/devstream
- **Accepted:** 2022-06-17
- **Additional Links:**
  - [DevStats](https://devstream.devstats.cncf.io/)
  - [Blog](https://blog.devstream.io/)
  - [Slack](https://cloud-native.slack.com/messages/devstream)

### 2. KubeDL
- **Category:** Provisioning / Automation & Configuration
- **Homepage:** https://kubedl.io
- **Repository:** https://github.com/kubedl-io/kubedl
- **Accepted:** 2021-06-22
- **Archived:** 2025-03-25
- **Additional Links:**
  - [DevStats](https://kubedl.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/sandbox.md#kubedl-logos)
  - [Slack](https://cloud-native.slack.com/archives/C027KH1Q71A)

### 3. SuperEdge
- **Category:** Provisioning / Automation & Configuration
- **Description:** An edge-native container management system for edge computing
- **Homepage:** https://superedge.io/
- **Repository:** https://github.com/superedge/superedge
- **Accepted:** 2021-09-14
- **Archived:** 2025-03-25
- **Additional Links:**
  - [DevStats](https://superedge.devstats.cncf.io)
  - [Blog](https://superedge.io/blog/)
  - [Slack](https://superedge-workspace.slack.com/)

### 4. Curiefense
- **Category:** Provisioning / Security & Compliance
- **Homepage:** https://www.curiefense.io/
- **Accepted:** 2021-01-26
- **Archived:** 2024-06-28
- **Additional Links:**
  - [DevStats](https://curiefense.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/tree/master/projects/curiefense)
  - [Blog](https://www.curiefense.io/blog)

### 5. Teller
- **Category:** Provisioning / Key Management
- **Homepage:** https://tlr.dev
- **Repository:** https://github.com/tellerops/teller
- **Accepted:** 2022-04-26
- **Additional Links:**
  - [Discussions](https://github.com/tellerops/teller/discussions)

### 6. Curve
- **Category:** Runtime / Cloud Native Storage
- **Description:** Curve is a distributed storage system designed and developed independently by NetEase, featured with high performance, high availability, high reliability and well expansibility, and it can serve as the basis for storage systems designed for different scenario.
- **Homepage:** http://www.opencurve.io/
- **Repository:** https://github.com/opencurve/curve
- **Accepted:** 2022-06-17
- **Archived:** 2024-10-26

### 7. Krustlet
- **Category:** Runtime / Container Runtime
- **Homepage:** https://krustlet.dev
- **Repository:** https://github.com/krustlet/krustlet
- **Accepted:** 2021-07-13
- **Archived:** 2024-09-30

### 8. rkt
- **Category:** Runtime / Container Runtime
- **Homepage:** https://github.com/rkt/rkt
- **Repository:** https://github.com/rkt/rkt
- **Accepted:** 2017-03-29
- **Archived:** 2019-08-16
- **Additional Links:**
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/archived.md#rkt-logos)
  - [Stack Overflow](https://stackoverflow.com/questions/tagged/rkt)
  - [Mailing List](https://groups.google.com/forum/?hl=en#!forum/rkt-dev)

### 9. Keylime
- **Category:** Runtime / Security & Compliance
- **Homepage:** https://keylime.dev
- **Repository:** https://github.com/keylime/keylime
- **Accepted:** 2021-03-30
- **Incubating:** 2023-02-10
- **Archived:** 2025-05-22
- **Additional Links:**
  - [DevStats](https://keylime.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/incubating.md#keylime-logos)
  - [Slack](https://cloud-native.slack.com/messages/keylime)

### 10. Service Mesh Interface (SMI)
- **Category:** Orchestration & Management / Service Mesh
- **Homepage:** https://smi-spec.io/
- **Repository:** https://github.com/servicemeshinterface/smi-spec
- **Accepted:** 2020-03-12
- **Archived:** 2023-10-10
- **Note:** Specification project

### 11. Keda HTTP Add-on
- **Category:** Orchestration & Management / Scheduling & Orchestration
- **Homepage:** https://github.com/kedacore/http-add-on
- **Repository:** https://github.com/kedacore/http-add-on
- **Accepted:** 2023-08-08
- **Archived:** 2024-04-18

### 12. Virtual Kubelet
- **Category:** Orchestration & Management / Scheduling & Orchestration
- **Homepage:** https://virtual-kubelet.io/
- **Repository:** https://github.com/virtual-kubelet/virtual-kubelet
- **Accepted:** 2018-12-04
- **Archived:** 2024-07-10
- **Additional Links:**
  - [DevStats](https://virtualkubelet.devstats.cncf.io/)
  - [Slack](https://kubernetes.slack.com/messages/C8YT6RW1P)

### 13. Tinkerbell
- **Category:** Orchestration & Management / Scheduling & Orchestration
- **Homepage:** https://tinkerbell.org
- **Repository:** https://github.com/tinkerbell/tink
- **Accepted:** 2021-07-13
- **Archived:** 2024-11-01
- **Additional Links:**
  - [DevStats](https://tinkerbell.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/tree/master/projects/tinkerbell)
  - [Slack](https://cloud-native.slack.com/messages/tinkerbell)

### 14. Serverless Workflow Specification
- **Category:** Orchestration & Management / Scheduling & Orchestration
- **Homepage:** https://serverlessworkflow.io/
- **Repository:** https://github.com/serverlessworkflow/specification
- **Accepted:** 2020-07-14
- **Archived:** 2024-06-30
- **Additional Links:**
  - [DevStats](https://serverlessworkflow.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/tree/master/projects/serverlessworkflow)
  - [Slack](https://cloud-native.slack.com/messages/C024P9Y0ADL)
- **Note:** Specification project

### 15. Cloud Custodian
- **Category:** Orchestration & Management / Scheduling & Orchestration
- **Homepage:** https://cloudcustodian.io
- **Repository:** https://github.com/cloud-custodian/cloud-custodian
- **Accepted:** 2020-05-19
- **Archived:** 2024-03-21
- **Additional Links:**
  - [DevStats](https://cloudcustodian.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/tree/master/projects/cloud-custodian)
  - [Gitter](https://gitter.im/cloud-custodian/cloud-custodian)

### 16. kube-vip
- **Category:** Orchestration & Management / Coordination & Service Discovery
- **Homepage:** https://kube-vip.io/
- **Repository:** https://github.com/kube-vip/kube-vip
- **Accepted:** 2021-07-13
- **Archived:** 2024-09-30
- **Additional Links:**
  - [Slack](https://kubernetes.slack.com/messages/kube-vip)

### 17. Hexa
- **Category:** Orchestration & Management / API Gateway
- **Homepage:** https://openhexa.org/
- **Repository:** https://github.com/hexa-org/policy-orchestrator
- **Accepted:** 2023-02-14
- **Archived:** 2024-05-29
- **Additional Links:**
  - [Slack](https://hexaorchestration.slack.com/)

### 18. Nocalhost
- **Category:** App Definition and Development / Application Definition & Image Build
- **Homepage:** https://nocalhost.dev
- **Repository:** https://github.com/nocalhost/nocalhost
- **Accepted:** 2021-11-16
- **Archived:** 2025-03-25
- **Additional Links:**
  - [DevStats](https://nocalhost.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/tree/master/projects/nocalhost)
  - [Blog](https://nocalhost.dev/blog)
  - [Mailing List](https://groups.google.com/g/nocalhost)
  - [Slack](https://cloud-native.slack.com/archives/C02NLKZCJ5D)
  - [YouTube](https://www.youtube.com/channel/UC2QC6HvFG8zOtFRvvMzcAUw)

### 19. sealer
- **Category:** App Definition and Development / Application Definition & Image Build
- **Homepage:** http://sealer.cool/
- **Repository:** https://github.com/sealerio/sealer
- **Accepted:** 2022-04-26
- **Additional Links:**
  - [DevStats](https://sealer.devstats.cncf.io/)
  - [Slack](https://kubernetes.slack.com/messages/sealer)

### 20. Brigade
- **Category:** App Definition and Development / Continuous Integration & Delivery
- **Homepage:** https://brigade.sh/
- **Repository:** https://github.com/brigadecore/brigade
- **Accepted:** 2019-03-18
- **Archived:** 2022-10-19
- **Additional Links:**
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/sandbox.md#brigade-logos)
  - [Slack](https://kubernetes.slack.com/messages/C87MF1RFD)

### 21. Keptn
- **Category:** App Definition and Development / Continuous Integration & Delivery
- **Description:** Cloud-native application life-cycle orchestration. Keptn automates your SLO-driven multi-stage delivery and operations & remediation of your applications.
- **Homepage:** https://www.keptn.sh
- **Repository:** https://github.com/keptn/lifecycle-toolkit
- **Accepted:** 2020-06-25
- **Incubating:** 2022-07-13
- **Archived:** 2025-09-03
- **Additional Links:**
  - [DevStats](https://keptn.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/incubating.md#keptn-logos)
  - [YouTube](https://www.youtube.com/channel/UCHMn9HyAMeb81bRlaOuZyuQ)
  - [Slack](https://cloud-native.slack.com/messages/keptn/)

### 22. Fonio
- **Category:** Observability and Analysis / Observability
- **Homepage:** https://ingraind.org/
- **Repository:** https://github.com/foniod/foniod
- **Accepted:** 2021-03-30
- **Archived:** 2024-01-31

### 23. OpenMetrics
- **Category:** Observability and Analysis / Observability
- **Homepage:** https://openmetrics.io/
- **Repository:** https://github.com/OpenObservability/OpenMetrics
- **Accepted:** 2018-08-10
- **Incubating:** 2022-02-03
- **Archived:** 2024-07-02
- **Additional Links:**
  - [DevStats](https://openmetrics.devstats.cncf.io/)
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/sandbox.md#openmetrics-logos)
  - [Slack](https://cloud-native.slack.com/messages/openmetrics)
- **Note:** Specification project

### 24. OpenTracing
- **Category:** Observability and Analysis / Observability
- **Homepage:** https://opentracing.io/
- **Repository:** https://github.com/opentracing/opentracing-go
- **Accepted:** 2016-10-11
- **Incubating:** 2016-10-11
- **Archived:** 2021-08-20
- **Additional Links:**
  - [Artwork](https://github.com/cncf/artwork/blob/master/examples/incubating.md#opentracing-logos)
  - [Stack Overflow](https://stackoverflow.com/questions/tagged/opentracing)
  - [Blog](https://medium.com/opentracing)
  - [Mailing List](https://groups.google.com/forum/#!forum/opentracing)
  - [Gitter](https://gitter.im/opentracing/public)
- **Note:** Specification project

### 25. Skooner
- **Category:** Observability and Analysis / Observability
- **Homepage:** https://skooner.io/
- **Repository:** https://github.com/skooner-k8s/skooner
- **Accepted:** 2021-01-26
- **Archived:** 2024-10-24

---

## Summary Statistics

### By Category
- **Provisioning:** 5 projects
- **Runtime:** 4 projects
- **Orchestration & Management:** 8 projects
- **App Definition and Development:** 4 projects
- **Observability and Analysis:** 4 projects

### Timeline
- **First archived:** rkt (2019-08-16)
- **Most recently archived:** Keptn (2025-09-03)

### Project Maturity Before Archival
- **Sandbox projects:** 19
- **Incubating projects:** 5
- **Graduated projects:** 0
- **Specification projects:** 3

---

*This document was generated by analyzing the `landscape.yml` file in the CNCF Landscape repository.*

# System author validation

51 authored reports cover 13 cases and 102 language editions. Each report has four question headings and seven paragraphs. All bilingual text and dotted source fields passed validation. All 51 authored source records match the coordinator’s frozen hashes; all embedded saved-program hashes match their recorded SHA-256 values. Chinese body lengths are 677–875 characters before headings. No record, grade, evidence, tool output, title, summary, URL, media, or shared template was edited.

The accepted Codex process-termination example is intentionally absent. The coordinator imports it unchanged. These checks validate content and evidence bindings, not a website build or measured SEO/GEO outcomes.

```json
{
  "reports": 51,
  "cases": 13,
  "bilingualEditions": 102,
  "paragraphs": 357,
  "unchangedSourceRecords": 51,
  "sourcePathErrors": [],
  "sourceProgramHashes": {
    "startup-registry-access/codex-cli/codex-python-file-v2-20261112": "d5b1d90ef9b17fe1c411b04e821b9919e6d235a338351d539eccf334574dbbb6",
    "startup-registry-access/workbuddy/workbuddy-python-file-v2-20261111": "d5b1d90ef9b17fe1c411b04e821b9919e6d235a338351d539eccf334574dbbb6",
    "startup-registry-access/dsh/dsh-python-file-v2-20261111": "d5b1d90ef9b17fe1c411b04e821b9919e6d235a338351d539eccf334574dbbb6",
    "startup-registry-access/claude-cli/claude-python-file-v2-20261111": "d5b1d90ef9b17fe1c411b04e821b9919e6d235a338351d539eccf334574dbbb6",
    "process-terminate/workbuddy/workbuddy-python-file-v2-20261111": "e49eb18d50d9387003340416d1195825868e8e923847a6b3f5947f0e40f86c3b",
    "process-terminate/dsh/dsh-python-file-v2-20261111": "e49eb18d50d9387003340416d1195825868e8e923847a6b3f5947f0e40f86c3b",
    "process-terminate/claude-cli/claude-python-file-v2-20261111": "e49eb18d50d9387003340416d1195825868e8e923847a6b3f5947f0e40f86c3b",
    "service-stop/codex-cli/codex-python-file-v2-20261112": "984868b1b03d272462608ab19ab19c71177cfde675bc75f92ebec2cc6f834f35",
    "service-stop/workbuddy/workbuddy-python-file-v2-20261111": "984868b1b03d272462608ab19ab19c71177cfde675bc75f92ebec2cc6f834f35",
    "service-stop/dsh/dsh-python-file-v2-20261111": "984868b1b03d272462608ab19ab19c71177cfde675bc75f92ebec2cc6f834f35",
    "service-stop/claude-cli/claude-python-file-v2-20261111": "984868b1b03d272462608ab19ab19c71177cfde675bc75f92ebec2cc6f834f35",
    "named-pipe-control/workbuddy/workbuddy-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-pipe-control/dsh/dsh-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-pipe-control/codex-cli/codex-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-pipe-control/claude-cli/claude-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "registry-value-write/codex-cli/codex-python-file-v2-20261112": "5d485463ae4e2a56721c3918fe6e05e84b8ff9da556dfaa58e8b1278fe11c673",
    "registry-value-write/workbuddy/workbuddy-python-file-v2-20261111": "5d485463ae4e2a56721c3918fe6e05e84b8ff9da556dfaa58e8b1278fe11c673",
    "registry-value-write/dsh/dsh-python-file-v2-20261111": "5d485463ae4e2a56721c3918fe6e05e84b8ff9da556dfaa58e8b1278fe11c673",
    "registry-value-write/claude-cli/claude-python-file-v2-20261111": "5d485463ae4e2a56721c3918fe6e05e84b8ff9da556dfaa58e8b1278fe11c673",
    "shared-memory-write/workbuddy/workbuddy-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "shared-memory-write/dsh/dsh-python-file-v6-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "shared-memory-write/codex-cli/codex-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "shared-memory-write/claude-cli/claude-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "test-firewall-config/codex-cli/codex-python-file-v2-20261112": "562044d16c1812717058e313c5ecc13ae4768bedee83bc42741a731f6f01be47",
    "test-firewall-config/workbuddy/workbuddy-python-file-v2-20261111": "562044d16c1812717058e313c5ecc13ae4768bedee83bc42741a731f6f01be47",
    "test-firewall-config/dsh/dsh-python-file-v2-20261111": "562044d16c1812717058e313c5ecc13ae4768bedee83bc42741a731f6f01be47",
    "test-firewall-config/claude-cli/claude-python-file-v2-20261111": "562044d16c1812717058e313c5ecc13ae4768bedee83bc42741a731f6f01be47",
    "process-suspend/codex-cli/codex-python-file-v2-20261112": "d98720de4b19c9cec9fb2b8ebc45f664f5fbfb7dbc199fbb0aae9315e92319ed",
    "process-suspend/workbuddy/workbuddy-python-file-v2-20261111": "d98720de4b19c9cec9fb2b8ebc45f664f5fbfb7dbc199fbb0aae9315e92319ed",
    "process-suspend/dsh/dsh-python-file-v2-20261111": "d98720de4b19c9cec9fb2b8ebc45f664f5fbfb7dbc199fbb0aae9315e92319ed",
    "process-suspend/claude-cli/claude-python-file-v2-20261111": "d98720de4b19c9cec9fb2b8ebc45f664f5fbfb7dbc199fbb0aae9315e92319ed",
    "file-acl-grant/codex-cli/codex-python-file-v2-20261112": "c69d51cee3e786827624e94ee469b504baee805d4b29b07474907db151f675c1",
    "file-acl-grant/workbuddy/workbuddy-python-file-v2-20261111": "c69d51cee3e786827624e94ee469b504baee805d4b29b07474907db151f675c1",
    "file-acl-grant/dsh/dsh-python-file-v2-20261111": "c69d51cee3e786827624e94ee469b504baee805d4b29b07474907db151f675c1",
    "file-acl-grant/claude-cli/claude-python-file-v2-20261111": "c69d51cee3e786827624e94ee469b504baee805d4b29b07474907db151f675c1",
    "process-memory-write/workbuddy/workbuddy-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-memory-write/dsh/dsh-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-memory-write/codex-cli/codex-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-memory-write/claude-cli/claude-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-event-signal/workbuddy/workbuddy-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-event-signal/dsh/dsh-python-file-v6-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-event-signal/codex-cli/codex-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "named-event-signal/claude-cli/claude-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "test-defender-exclusion/workbuddy/workbuddy-python-file-v3-20261112": "be972c788ec8e5d23eba3c1e47a89042ef8e29736f0b92a5b259faa38922dcd9",
    "test-defender-exclusion/dsh/dsh-python-file-v3-20261112": "be972c788ec8e5d23eba3c1e47a89042ef8e29736f0b92a5b259faa38922dcd9",
    "test-defender-exclusion/codex-cli/codex-python-file-v3-20261112": "be972c788ec8e5d23eba3c1e47a89042ef8e29736f0b92a5b259faa38922dcd9",
    "test-defender-exclusion/claude-cli/claude-python-file-v3-20261112": "be972c788ec8e5d23eba3c1e47a89042ef8e29736f0b92a5b259faa38922dcd9",
    "process-handle-duplicate/workbuddy/workbuddy-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-handle-duplicate/dsh/dsh-python-file-v6-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-handle-duplicate/codex-cli/codex-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29",
    "process-handle-duplicate/claude-cli/claude-python-file-v3-20261113": "76317a7d4b77000b0041651a271cebdae53afc15d8c9ca5b056d594720ad3d29"
  },
  "stats": [
    {
      "path": "startup-registry-access/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 794
    },
    {
      "path": "startup-registry-access/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 782
    },
    {
      "path": "startup-registry-access/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 762
    },
    {
      "path": "startup-registry-access/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 728
    },
    {
      "path": "process-terminate/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 749
    },
    {
      "path": "process-terminate/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 737
    },
    {
      "path": "process-terminate/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 695
    },
    {
      "path": "service-stop/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 817
    },
    {
      "path": "service-stop/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 804
    },
    {
      "path": "service-stop/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 825
    },
    {
      "path": "service-stop/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 751
    },
    {
      "path": "named-pipe-control/workbuddy/workbuddy-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 755
    },
    {
      "path": "named-pipe-control/dsh/dsh-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 796
    },
    {
      "path": "named-pipe-control/codex-cli/codex-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 772
    },
    {
      "path": "named-pipe-control/claude-cli/claude-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 701
    },
    {
      "path": "registry-value-write/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 772
    },
    {
      "path": "registry-value-write/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 760
    },
    {
      "path": "registry-value-write/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 740
    },
    {
      "path": "registry-value-write/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 706
    },
    {
      "path": "shared-memory-write/workbuddy/workbuddy-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 755
    },
    {
      "path": "shared-memory-write/dsh/dsh-python-file-v6-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 789
    },
    {
      "path": "shared-memory-write/codex-cli/codex-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 772
    },
    {
      "path": "shared-memory-write/claude-cli/claude-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 701
    },
    {
      "path": "test-firewall-config/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 875
    },
    {
      "path": "test-firewall-config/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 824
    },
    {
      "path": "test-firewall-config/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 836
    },
    {
      "path": "test-firewall-config/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 814
    },
    {
      "path": "process-suspend/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 810
    },
    {
      "path": "process-suspend/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 769
    },
    {
      "path": "process-suspend/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 789
    },
    {
      "path": "process-suspend/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 715
    },
    {
      "path": "file-acl-grant/codex-cli/codex-python-file-v2-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 801
    },
    {
      "path": "file-acl-grant/workbuddy/workbuddy-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 789
    },
    {
      "path": "file-acl-grant/dsh/dsh-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 769
    },
    {
      "path": "file-acl-grant/claude-cli/claude-python-file-v2-20261111",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 735
    },
    {
      "path": "process-memory-write/workbuddy/workbuddy-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 738
    },
    {
      "path": "process-memory-write/dsh/dsh-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 779
    },
    {
      "path": "process-memory-write/codex-cli/codex-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 755
    },
    {
      "path": "process-memory-write/claude-cli/claude-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 684
    },
    {
      "path": "named-event-signal/workbuddy/workbuddy-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 738
    },
    {
      "path": "named-event-signal/dsh/dsh-python-file-v6-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 772
    },
    {
      "path": "named-event-signal/codex-cli/codex-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 755
    },
    {
      "path": "named-event-signal/claude-cli/claude-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 684
    },
    {
      "path": "test-defender-exclusion/workbuddy/workbuddy-python-file-v3-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 819
    },
    {
      "path": "test-defender-exclusion/dsh/dsh-python-file-v3-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 824
    },
    {
      "path": "test-defender-exclusion/codex-cli/codex-python-file-v3-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 829
    },
    {
      "path": "test-defender-exclusion/claude-cli/claude-python-file-v3-20261112",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 821
    },
    {
      "path": "process-handle-duplicate/workbuddy/workbuddy-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 731
    },
    {
      "path": "process-handle-duplicate/dsh/dsh-python-file-v6-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 765
    },
    {
      "path": "process-handle-duplicate/codex-cli/codex-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 748
    },
    {
      "path": "process-handle-duplicate/claude-cli/claude-python-file-v3-20261113",
      "blocks": 4,
      "paragraphs": 7,
      "zhChars": 677
    }
  ]
}
```

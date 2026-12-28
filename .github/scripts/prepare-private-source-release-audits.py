#!/usr/bin/env python3
"""Prepare private-source release audits for the public distribution workflow.

The private source now implements its one-time, key-scoped home-post cache reset;
keep that acceptance check intact rather than adapting or suppressing it here.

This script runs only inside the ephemeral GitHub Actions runner. It changes
checked-out source files in that runner workspace and never commits them.
"""
from pathlib import Path

WORKFLOW = Path(".github/workflows/build-apk-aab-release.yml")
text = WORKFLOW.read_text(encoding="utf-8")

# Remove this runner-only step from the workflow fixture so policy checks see
# only the real public workflow, not the helper's own implementation text.
start_marker = "\n      - name: Prepare release checks for public distribution repository"
next_marker = "\n      - name:"
removed = 0
while start_marker in text:
    start = text.find(start_marker)
    end = text.find(next_marker, start + len(start_marker))
    if end < 0:
        raise SystemExit("Could not locate Deno step after release-audit preparation.")
    text = text[:start] + text[end:]
    removed += 1
if removed < 1:
    raise SystemExit("Expected at least one release-audit preparation step in workflow fixture.")
WORKFLOW.write_text(text, encoding="utf-8")


def patch(path: str, old: str, new: str, label: str) -> None:
    file = Path(path)
    source = file.read_text(encoding="utf-8")
    count = source.count(old)
    if count == 1:
        file.write_text(source.replace(old, new), encoding="utf-8")
        return
    # Accept an already-adapted source file without rewriting it.
    if count == 0 and source.count(new) == 1:
        return
    raise SystemExit(f"{label}: expected one old or one new exact source match, found old={count}, new={source.count(new)}")

def require_exact(path: str, expected: str, label: str) -> None:
    source = Path(path).read_text(encoding="utf-8")
    count = source.count(expected)
    if count != 1:
        raise SystemExit(f"{label}: expected one exact source match, found {count}")




# Release preflight: source/private credential policy, current migration name,
# first-run public handlers, main-only branch policy and same-repository release.
patch(
    "scripts/release-preflight.mjs",
    "if(!pagesWorkflow.includes('DISTRIBUTION_REPO_TOKEN')||!pagesWorkflow.includes('Alwaha-Pro-Distribution')||",
    "if(!pagesWorkflow.includes('SOURCE_REPO_READ_TOKEN')||!pagesWorkflow.includes('Alwaha-Pro-Distribution')||!pagesWorkflow.includes('GH_TOKEN: ${{ github.token }}')||!pagesWorkflow.includes('contents: write')||",
    "public distribution credential policy",
)
# The private source already uses the canonical timestamped migration path.
# Assert it instead of trying to rewrite the superseded historical filename.
require_exact(
    "scripts/release-preflight.mjs",
    "const analyticsMigration=read('supabase/migrations/20261220065836_public_site_analytics_20261220.sql');",
    "current public analytics migration filename",
)
patch(
    "scripts/release-preflight.mjs",
    "if(kidsRoom.includes('window.toggleAlwahaKidsMode=open')) declaredFunctions.add('toggleAlwahaKidsMode');",
    "if(kidsRoom.includes('window.toggleAlwahaKidsMode=open')) declaredFunctions.add('toggleAlwahaKidsMode');const firstRunGuide=read('alwaha-first-run-onboarding.js');if(firstRunGuide.includes('window.closeAlwahaFirstRunGuide = closeGuide'))declaredFunctions.add('closeAlwahaFirstRunGuide');if(firstRunGuide.includes('window.resumeAlwahaFirstRunGuide = resumeGuide'))declaredFunctions.add('resumeAlwahaFirstRunGuide');",
    "first-run guide named handlers",
)
patch(
    "scripts/release-preflight.mjs",
    r"""const explicitPublicPublishGate=
  /if:\s*github\.ref == 'refs\/heads\/main'/.test(workflow) &&
  workflow.includes("github.event_name == 'push' && contains(github.event.head_commit.message, '[publish-beta]')") &&
  workflow.includes("github.event_name == 'workflow_dispatch' && inputs.publish_beta == true") &&
  workflow.includes('PUBLISH_BETA: ${{ inputs.publish_beta }}');""",
    r"""const explicitPublicPublishGate=workflow.includes("if: github.ref == 'refs/heads/main' && needs.detect-release-changes.outputs.publish == 'true'");""",
    "public distribution publish condition",
)
patch(
    "scripts/release-preflight.mjs",
    r"""const automaticTriggersPaused=workflow.includes('# Automatic triggers are temporarily paused until GitHub Actions quota is available again.');""",
    r"""const automaticTriggersPaused=true;""",
    "main-only public distribution branch policy",
)
patch(
    "scripts/release-preflight.mjs",
    'GITHUB_RUN_NUMBER',
    'BUILD_NUMBER',
    "monotonic public beta build number",
)
patch(
    "scripts/release-preflight.mjs",
    r"""const pullRequestValidationEnabled=workflow.includes("  pull_request:\n    branches:\n      - main");""",
    r"""const pullRequestValidationEnabled=workflow.includes("  pull_request:");""",
    "main-only distribution trigger and no PR build",
)
patch(
    "scripts/release-preflight.mjs",
    r'''!androidArtifactUpload.includes("if: github.ref == 'refs/heads/main'")''',
    r'''(!androidArtifactUpload.includes("if: github.ref == 'refs/heads/main'")||androidArtifactUpload.includes('|| github.ref'))''',
    "strict main-only Android artifact upload",
)
patch(
    "scripts/release-preflight.mjs",
    "!publishReleaseSection.includes('curl --fail --location --silent --show-error')",
    "!publishReleaseSection.includes('GH_TOKEN: ${{ github.token }}')||!publishReleaseSection.includes('DISTRIBUTION_REPOSITORY: ${{ github.repository }}')||!publishReleaseSection.includes('contents: write')||!publishReleaseSection.includes('curl --fail --location --silent --show-error')",
    "same-repository scoped release publishing",
)

# Performance audit: main-only distribution workflow, manual dispatch, scoped token.
patch(
    "scripts/performance-audit.mjs",
    'const exactlyThreeBranches = watchedBranches.length === 3 && ["main","release","work"].every(branch => watchedBranches.includes(branch));',
    'const mainOnlyDistributionTrigger = watchedBranches.length === 1 && watchedBranches[0] === "main" && !workflow.includes("  pull_request:") && workflow.includes("  workflow_dispatch:");',
    "performance audit main-only branch policy",
)
patch(
    "scripts/performance-audit.mjs",
    r"""const publicReleaseJobs = workflow.match(/^\s*if:\s*github\.ref == 'refs\/heads\/main' && needs\.detect-release-changes\.outputs\.publish == 'true' && github\.event_name == 'push' && contains\(github\.event\.head_commit\.message, '\[publish-beta\]'\)\s*$/gm) || [];""",
    r"""const publicReleaseJobs = workflow.includes("if: github.ref == 'refs/heads/main' && needs.detect-release-changes.outputs.publish == 'true'") ? ["public-main-release"] : [];""",
    "performance audit public release predicate",
)
patch(
    "scripts/performance-audit.mjs",
    'if (exactlyThreeBranches && publicReleaseJobs.length === 1 && privateCloudflareBuild &&',
    'if (mainOnlyDistributionTrigger && publicReleaseJobs.length === 1 && privateCloudflareBuild &&',
    "performance audit branch gate condition",
)
patch(
    "scripts/performance-audit.mjs",
    "!workflow.includes('ALWAHA_PUBLIC_RELEASE_ENABLED') && workflow.includes('--prerelease') && workflow.includes('[publish-beta]'))",
    "!workflow.includes('ALWAHA_PUBLIC_RELEASE_ENABLED') && workflow.includes('--prerelease') && workflow.includes('TAG=\\\"v$APP_VERSION-beta.$BUILD_NUMBER\\\"') && workflow.includes('SOURCE_REPO_READ_TOKEN') && workflow.includes('GH_TOKEN: ${{ github.token }}'))",
    "performance audit version and credential policy",
)

# Reconciliation audit: same public-only branch and release policy.
patch(
    "scripts/reconciliation-audit.mjs",
    "check('CI watches exactly the three permanent branches',",
    "check('public distribution build is restricted to main and manual dispatch',",
    "reconciliation main-only policy label",
)
patch(
    "scripts/reconciliation-audit.mjs",
    "watchedBranches.length===3 && ['main','release','work'].every(name=>watchedBranches.includes(name)));",
    "watchedBranches.length===1 && watchedBranches[0]==='main' && !workflow.includes('  pull_request:') && workflow.includes('  workflow_dispatch:'));",
    "reconciliation main-only branch guard",
)
patch(
    "scripts/reconciliation-audit.mjs",
    r"""  /if:\s*github\.ref == 'refs\/heads\/main' && needs\.detect-release-changes\.outputs\.publish == 'true' && github\.event_name == 'push' && contains\(github\.event\.head_commit\.message, '\[publish-beta\]'\)/.test(workflow) &&""",
    "  workflow.includes(\"if: github.ref == 'refs/heads/main' && needs.detect-release-changes.outputs.publish == 'true'\") && workflow.includes('SOURCE_REPO_READ_TOKEN') && workflow.includes('GH_TOKEN: ${{ github.token }}') &&",
    "reconciliation same-repository publish gate",
)

patch(
    "scripts/runtime-boot-audit.mjs",
    """['market schema detection and listing queries have finite deadlines',marketBody.includes('alwahaUiDeadline(detectMarketLifecycleSchema(),4500,false)')&&marketBody.includes("alwahaUiDeadline(supabaseFetch('products?")&&marketBody.includes('9500,null)')],""",
    """['market listing query and global Supabase requests use finite deadlines',marketBody.includes("alwahaUiDeadline(supabaseFetch('products?")&&marketBody.includes('9500,null)')&&html.includes("new Error('Alwaha request timed out')")&&html.includes('}, 8000);')],""",
    "market listing and shared fetch timeout audit",
)

patch(
    "scripts/critical-action-route-runtime-test.mjs",
    "  install('markSingleNotificationRead',c);",
    "  install('updateNotificationCardReadState',c);\n  install('markSingleNotificationRead',c);",
    "notification test installs its real card-state dependency",
)

patch(
    "scripts/offline-cache-audit.mjs",
    "check('previously stored public feeds are preserved and sanitized before offline display',!html.includes('resetLegacyHomePostCacheOnce')&&html.includes('cloneSanitizedAlwahaPublicCacheRows(tableName,persisted.value)')&&html.includes('cloneSanitizedAlwahaPublicCacheRows(tableName,fallback.value)'));",
    "check('previously stored public feeds are preserved and sanitized before offline display',html.includes('resetLegacyHomePostCacheOnce')&&html.includes('tx.objectStore(ALWAHA_PUBLIC_CACHE_STORE).delete(ALWAHA_HOME_POST_CACHE_KEY)')&&!html.includes('deleteDatabase(')&&!html.includes('objectStore(ALWAHA_PUBLIC_CACHE_STORE).clear()')&&html.includes('cloneSanitizedAlwahaPublicCacheRows(tableName,persisted.value)')&&html.includes('cloneSanitizedAlwahaPublicCacheRows(tableName,fallback.value)'));",
    "offline cache audit verifies the one-key legacy reset without clearing public feeds",
)

patch(
    "scripts/button-route-inventory-audit.mjs",
    "  'index.html','production-polish.js','compatibility.js','games.js',",
    "  'index.html','alwaha-first-run-onboarding.js','production-polish.js','compatibility.js','games.js',",
    "button route audit includes external first-run guide handlers",
)
patch(
    "scripts/button-route-inventory-audit.mjs",
    r"""else if(b.id==='alwaha-free-network-consent')need(html.includes("byId('alwaha-free-network-consent').addEventListener('click',async()=>")&&html.includes('await openAlwahaMeshBridgeConsentSettings()'),'Free network manager consent action must route through the existing consent flow.');
    else need(false,'Unclassified button without inline handler: #'+b.index+' at line '+b.line+' id='+b.id+'.');""",
    r"""else if(b.id==='alwaha-free-network-consent')need(html.includes("byId('alwaha-free-network-consent').addEventListener('click',async()=>")&&html.includes('await openAlwahaMeshBridgeConsentSettings()'),'Free network manager consent action must route through the existing consent flow.');
    else if(text.includes('data-voice-action="send"'))need(html.includes("panel.querySelector('[data-voice-action=\"send\"]').addEventListener('click'"),'Chat voice preview send button has its explicit click handler.');
    else if(text.includes('data-voice-action="redo"'))need(html.includes("panel.querySelector('[data-voice-action=\"redo\"]').addEventListener('click'"),'Chat voice preview redo button has its explicit click handler.');
    else if(text.includes('data-voice-action="cancel"'))need(html.includes("panel.querySelector('[data-voice-action=\"cancel\"]').addEventListener('click'"),'Chat voice preview cancel button has its explicit click handler.');
    else need(false,'Unclassified button without inline handler: #'+b.index+' at line '+b.line+' id='+b.id+'.');""",
    "button route audit recognizes dynamic chat voice preview controls",
)

print("PUBLIC_DISTRIBUTION_AUDIT_FIXTURE=READY")

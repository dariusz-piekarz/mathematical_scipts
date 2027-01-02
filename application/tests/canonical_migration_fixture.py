"""Explicit expected chapter owners after the recorded ME/GMT, AA and LA cutovers.

Keep literal historical reference strings separate from current endpoints.
The production resolver must still prove each alias against actual labels.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ALIASES = ROOT / "application/config/ALIASY_PO_SCALENIACH.json"
ME_TO_GMT = {
    "ME-24": "GMT-01", "ME-25": "GMT-02", "ME-26": "GMT-04",
    "ME-27": "GMT-07", "ME-28": "GMT-10", "ME-29": "GMT-16",
    "ME-30": "GMT-09",
}


# Current owners after the recorded AA and LA splits, checked against labels
# on c1af8e2e9 and the active catalog; one lookup, never an alias chain.
ALGEBRA_CUTOVER = {
    "AA-20": "TG-01",
    "AA-21": "TG-02",
    "AA-22": "TG-03",
    "AA-23": "TG-04",
    "AA-24": "TG-05",
    "AA-25": "TG-06",
    "AA-26": "TG-07",
    "AA-27": "TG-08",
    "AA-28": "TG-09",
    "AA-29": "TG-10",
    "AA-30": "TG-11",
    "AA-31": "AA-20",
    "AA-32": "TG-12",
    "AA-33": "TG-13",
    "AA-34": "TG-14",
    "AA-35": "TG-15",
    "AA-36": "TG-16",
    "AA-37": "AA-21",
    "AA-38": "AA-22",
    "AA-39": "AA-23",
    "AA-40": "AA-24",
    "AA-41": "TR-01",
    "AA-42": "TR-02",
    "AA-43": "DA-01",
    "AA-44": "DA-03",
    "AA-45": "DA-04",
    "AA-46": "DA-05",
    "AA-47": "DA-06",
    "AA-48": "DA-07",
    "AA-49": "DA-08",
    "AA-50": "DA-09",
    "AA-51": "AA-25",
    "AA-52": "AA-26",
    "AA-53": "TR-03",
    "AA-54": "TR-04",
    "AA-55": "TR-05",
    "AA-56": "LIE-01",
    "AA-57": "LIE-02",
    "AA-58": "LIE-03",
    "AA-59": "LIE-04",
    "AA-60": "LIE-05",
    "AA-61": "LIE-06",
    "AA-62": "LIE-07",
    "AA-63": "LIE-08",
    "AA-64": "LIE-09",
    "AA-65": "LIE-10",
    "AA-66": "LIE-11",
    "AA-67": "LIE-12",
    "AA-68": "LIE-13",
    "AA-69": "LIE-14",
    "AA-70": "LIE-15",
    "AA-71": "LIE-16",
    "AA-72": "LIE-17",
    "LA-22": "TS-01",
    "LA-23": "TS-02",
    "LA-24": "TS-06",
    "LA-25": "TS-03",
    "LA-26": "TS-07",
    "LA-27": "TS-04",
    "LA-28": "TS-05",
    "LA-29": "LA-25",
    "LA-30": "LA-26",
    "LA-31": "LA-27",
    "LA-32": "LA-28"
}


CAT_TO_KAT = {"CAT-23": "KAT-23", "CAT-24": "KAT-24"}

# These sources now cite the current chapter explicitly. Keep this table
# separate from historical owner cutovers: present AA-24 is not old AA-24.
CURRENT_READING_LITERALS = {
    ("ALG-01", "AA-21", "aa:def:algebraic-closure"): "TG-02",
    ("ALG-05", "AA-40", "aa:prz:integral-cusp-normalization"): "AA-24",
    ("ALG-08", "AA-37", "aa:tw:transcendence-degree"): "AA-21",
    ("ALG-17", "AA-39", "aa:tw:krull-quotient-primes"): "AA-23",
    ("ALG-17", "AA-39", "aa:cor:krull-height-local"): "AA-23",
    ("ALG-17", "AA-39", "aa:tw:krull-localization-primes"): "AA-23",
    ("ALG-17", "AA-39", "aa:def:krull-dimension"): "AA-23",
    ("ALG-03", "AA-40", "aa:prz:integral-cusp-normalization"): "AA-24",
    ("ALG-04", "AA-39", "aa:def:krull-dimension"): "AA-23",
    ("ALG-04", "AA-37", "aa:tw:transcendence-degree"): "AA-21",
    ("RTPC-28", "ME-25", "thm:lebesgue-diff-25"): "GMT-02",
}


# Explicit label-level AP migration; a chapter-level map is not valid for AA-12/13.
AP_TARGETS = {
    ("ALG-04", "st:kahler"): ("AP-22", "st:kahler"),
    ("ALG-12", "ga:st:jacobian-lifting"): ("AP-22", "ga:st:jacobian-lifting"),
    ("ALG-17", "ga:def:local-cm-type"): ("AP-21", "ga:def:local-cm-type"),
    ("ALG-17", "ga:lem:local-ext-change-regular"): ("AP-21", "ga:lem:local-ext-change-regular"),
    ("ALG-17", "ga:cor:local-type-reduction"): ("AP-21", "ga:cor:local-type-reduction"),
    ("ALG-17", "ga:def:local-socle"): ("AP-21", "ga:def:local-socle"),
    ("ALG-17", "ga:def:local-gorenstein"): ("AP-21", "ga:def:local-gorenstein"),
    ("ALG-17", "ga:cor:local-gorenstein-socle"): ("AP-21", "ga:cor:local-gorenstein-socle"),
    ("ALG-17", "ga:thm:local-ci-gorenstein"): ("AP-21", "ga:thm:local-ci-gorenstein"),
    ("ALG-17", "ga:lem:local-artinian-k-dual"): ("AP-21", "ga:lem:local-artinian-k-dual"),
    ("ALG-17", "ga:ex:local-artinian-types"): ("AP-21", "ga:ex:local-artinian-types"),
    ("ALG-17", "ga:lem:local-finite-length-ext"): ("AP-21", "ga:lem:local-finite-length-ext"),
    ("ALG-17", "ga:thm:local-canonical-existence"): ("AP-21", "ga:thm:local-canonical-existence"),
    ("ALG-17", "ga:lem:local-canonical-artin-type"): ("AP-21", "ga:lem:local-canonical-artin-type"),
    ("ALG-17", "ga:thm:local-canonical-gorenstein"): ("AP-21", "ga:thm:local-canonical-gorenstein"),
    ("ALG-17", "ga:ex:local-canonical-ci"): ("AP-21", "ga:ex:local-canonical-ci"),
    ("ALG-17", "ga:def:local-injective-dimension"): ("AP-21", "ga:def:local-injective-dimension"),
    ("ALG-17", "ga:lem:local-injective-test"): ("AP-21", "ga:lem:local-injective-test"),
    ("ALG-17", "ga:lem:local-minimal-free-resolution"): ("AP-21", "ga:lem:local-minimal-free-resolution"),
    ("ALG-17", "ga:thm:local-regular-injective-dimension"): ("AP-21", "ga:thm:local-regular-injective-dimension"),
    ("ALG-17", "ga:thm:local-canonical-injective-dimension"): ("AP-21", "ga:thm:local-canonical-injective-dimension"),
    ("ALG-17", "ga:lem:local-artin-finite-injective"): ("AP-21", "ga:lem:local-artin-finite-injective"),
    ("ALG-17", "ga:thm:local-gorenstein-injective"): ("AP-21", "ga:thm:local-gorenstein-injective"),
    ("ALG-17", "ga:ex:local-gorenstein-not-ci"): ("AP-21", "ga:ex:local-gorenstein-not-ci"),
    ("ALG-17", "ga:ex:local-hilbert-samuel-examples"): ("AP-21", "ga:ex:local-hilbert-samuel-examples"),
    ("ALG-17", "ga:def:local-complete-intersection"): ("AP-20", "ga:def:local-complete-intersection"),
    ("ALG-17", "ga:thm:local-ci-cm"): ("AP-20", "ga:thm:local-ci-cm"),
    ("ALG-17", "ga:cor:local-hypersurface-cm"): ("AP-20", "ga:cor:local-hypersurface-cm"),
    ("ALG-17", "ga:ex:local-ci-fat-point"): ("AP-20", "ga:ex:local-ci-fat-point"),
    ("ALG-17", "ga:def:local-serre-conditions"): ("AP-20", "ga:def:local-serre-conditions"),
    ("ALG-17", "ga:lem:local-serre-s1-ass"): ("AP-20", "ga:lem:local-serre-s1-ass"),
    ("ALG-17", "ga:thm:local-serre-reduced"): ("AP-20", "ga:thm:local-serre-reduced"),
    ("ALG-17", "ga:lem:local-serre-s2-intersection"): ("AP-20", "ga:lem:local-serre-s2-intersection"),
    ("ALG-17", "ga:lem:local-normal-depth-two"): ("AP-20", "ga:lem:local-normal-depth-two"),
    ("ALG-17", "ga:thm:local-serre-normality"): ("AP-20", "ga:thm:local-serre-normality"),
    ("ALG-17", "ga:ex:local-serre-s2-not-r1"): ("AP-20", "ga:ex:local-serre-s2-not-r1"),
    ("ALG-17", "ga:ex:local-serre-r1-not-s2"): ("AP-20", "ga:ex:local-serre-r1-not-s2"),
    ("ALG-17", "ga:lem:local-ci-quadratic-bound"): ("AP-20", "ga:lem:local-ci-quadratic-bound"),
    ("ALG-17", "ga:sec:local-depth"): ("AP-19", "ap:sec:local-depth"),
    ("ALG-17", "ga:lem:local-depth-dimension-drop"): ("AP-19", "ga:lem:local-depth-dimension-drop"),
    ("ALG-17", "ga:def:local-depth"): ("AP-19", "ga:def:local-depth"),
    ("ALG-17", "ga:lem:local-depth-zero"): ("AP-19", "ga:lem:local-depth-zero"),
    ("ALG-17", "ga:lem:local-ext-residue-action"): ("AP-19", "ga:lem:local-ext-residue-action"),
    ("ALG-17", "ga:thm:local-depth-ext"): ("AP-19", "ga:thm:local-depth-ext"),
    ("ALG-17", "ga:ex:local-depth-embedded"): ("AP-19", "ga:ex:local-depth-embedded"),
    ("ALG-17", "ga:sec:local-cohen-macaulay"): ("AP-19", "ap:sec:local-cohen-macaulay"),
    ("ALG-17", "ga:lem:local-ass-regular-reduction"): ("AP-19", "ga:lem:local-ass-regular-reduction"),
    ("ALG-17", "ga:thm:local-depth-associated-bound"): ("AP-19", "ga:thm:local-depth-associated-bound"),
    ("ALG-17", "ga:def:local-cohen-macaulay"): ("AP-19", "ga:def:local-cohen-macaulay"),
    ("ALG-17", "ga:cor:local-regular-cm"): ("AP-19", "ga:cor:local-regular-cm"),
    ("ALG-17", "ga:cor:local-cm-ass-equidimensional"): ("AP-19", "ga:cor:local-cm-ass-equidimensional"),
    ("ALG-17", "ga:def:local-module-parameters"): ("AP-19", "ga:def:local-module-parameters"),
    ("ALG-17", "ga:lem:local-module-parameters"): ("AP-19", "ga:lem:local-module-parameters"),
    ("ALG-17", "ga:thm:local-cm-parameters"): ("AP-19", "ga:thm:local-cm-parameters"),
    ("ALG-17", "ga:thm:local-depth-localization-bound"): ("AP-19", "ga:thm:local-depth-localization-bound"),
    ("ALG-17", "ga:cor:local-cm-localization"): ("AP-19", "ga:cor:local-cm-localization"),
    ("ALG-17", "ga:ex:local-cm-node"): ("AP-19", "ga:ex:local-cm-node"),
    ("ALG-17", "ga:thm:local-regular-graded"): ("AP-18", "ga:thm:local-regular-graded"),
    ("ALG-17", "ga:lem:local-graded-regular-quotient"): ("AP-18", "ga:lem:local-graded-regular-quotient"),
    ("ALG-17", "ga:def:local-regular-sequence"): ("AP-18", "ga:def:local-regular-sequence"),
    ("ALG-17", "ga:thm:local-regular-parameters"): ("AP-18", "ga:thm:local-regular-parameters"),
    ("ALG-17", "ga:cor:local-regular-dvr"): ("AP-18", "ga:cor:local-regular-dvr"),
    ("ALG-17", "ga:ex:local-parameters-not-minimal-generators"): ("AP-18", "ga:ex:local-parameters-not-minimal-generators"),
    ("ALG-17", "ga:def:local-koszul"): ("AP-18", "ga:def:local-koszul"),
    ("ALG-17", "ga:st:local-koszul-basic"): ("AP-18", "ga:st:local-koszul-basic"),
    ("ALG-17", "ga:lem:local-koszul-extension"): ("AP-18", "ga:lem:local-koszul-extension"),
    ("ALG-17", "ga:thm:local-koszul-regular"): ("AP-18", "ga:thm:local-koszul-regular"),
    ("ALG-17", "ga:cor:local-regular-permutation"): ("AP-18", "ga:cor:local-regular-permutation"),
    ("ALG-17", "ga:thm:local-koszul-self-dual"): ("AP-18", "ga:thm:local-koszul-self-dual"),
    ("ALG-17", "ga:ex:local-koszul-two-elements"): ("AP-18", "ga:ex:local-koszul-two-elements"),
    ("ALG-18", "ga:lem:family-filtered-injectivity"): ("AP-18", "ga:lem:family-filtered-injectivity"),
    ("ALG-18", "ga:lem:family-regular-ideal-colon"): ("AP-18", "ga:lem:family-regular-ideal-colon"),
    ("ALG-18", "ga:thm:family-regular-ideal-graded"): ("AP-18", "ga:thm:family-regular-ideal-graded"),
    ("ALG-18", "ga:cor:family-regular-ideal-symmetric"): ("AP-18", "ga:cor:family-regular-ideal-symmetric"),
    ("ALG-15", "ga:thm:normal-intersection-height-one"): ("AP-17", "ga:thm:normal-intersection-height-one"),
    ("ALG-15", "ga:lem:fractional-module-double-dual"): ("AP-17", "ga:lem:fractional-module-double-dual"),
    ("ALG-17", "ga:ex:local-affine-regular"): ("AP-16", "ga:ex:local-affine-regular"),
    ("ALG-17", "ga:def:local-hilbert-samuel"): ("AP-16", "ga:def:local-hilbert-samuel"),
    ("ALG-17", "ga:thm:local-hilbert-samuel-polynomial"): ("AP-16", "ga:thm:local-hilbert-samuel-polynomial"),
    ("ALG-17", "ga:lem:local-hilbert-samuel-quotient"): ("AP-16", "ga:lem:local-hilbert-samuel-quotient"),
    ("ALG-17", "ga:lem:local-chain-hilbert-bound"): ("AP-16", "ga:lem:local-chain-hilbert-bound"),
    ("ALG-17", "ga:lem:local-system-parameters"): ("AP-16", "ga:lem:local-system-parameters"),
    ("ALG-17", "ga:lem:local-primary-generator-bound"): ("AP-16", "ga:lem:local-primary-generator-bound"),
    ("ALG-17", "ga:thm:local-hilbert-samuel-dimension"): ("AP-16", "ga:thm:local-hilbert-samuel-dimension"),
    ("ALG-17", "ga:cor:local-krull-height"): ("AP-16", "ga:cor:local-krull-height"),
    ("ALG-04", "lem:param-local"): ("AP-15", "lem:param-local"),
    ("ALG-04", "tw:dvr"): ("AP-15", "tw:dvr"),
    ("ALG-15", "ga:thm:normal-local-dvr"): ("AP-15", "ga:thm:normal-local-dvr"),
    ("ALG-17", "ga:def:local-associated-graded"): ("AP-14", "ga:def:local-associated-graded"),
    ("ALG-17", "ga:thm:local-graded-surjection"): ("AP-14", "ga:thm:local-graded-surjection"),
    ("ALG-17", "ga:lem:local-graded-localization"): ("AP-14", "ga:lem:local-graded-localization"),
    ("ALG-17", "ga:ex:local-node-and-dual-numbers"): ("AP-14", "ga:ex:local-node-and-dual-numbers"),
    ("ALG-17", "ga:def:local-rees"): ("AP-14", "ga:def:local-rees"),
    ("ALG-17", "ga:lem:local-rees-finite"): ("AP-14", "ga:lem:local-rees-finite"),
    ("ALG-17", "ga:thm:local-artin-rees"): ("AP-14", "ga:thm:local-artin-rees"),
    ("ALG-17", "ga:cor:local-adic-submodule"): ("AP-14", "ga:cor:local-adic-submodule"),
    ("ALG-17", "ga:ex:local-artin-rees-shift"): ("AP-14", "ga:ex:local-artin-rees-shift"),
    ("ALG-17", "ga:thm:local-krull-intersection"): ("AP-14", "ga:thm:local-krull-intersection"),
    ("ALG-17", "ga:cor:local-finite-order"): ("AP-14", "ga:cor:local-finite-order"),
    ("ALG-17", "ga:cor:local-graded-domain"): ("AP-14", "ga:cor:local-graded-domain"),
    ("ALG-17", "ga:ex:local-krull-jacobson"): ("AP-14", "ga:ex:local-krull-jacobson"),
    ("ALG-18", "ga:def:family-extended-rees"): ("AP-14", "ga:def:family-extended-rees"),
    ("ALG-18", "ga:thm:family-extended-rees-fibers"): ("AP-14", "ga:thm:family-extended-rees-fibers"),
    ("ALG-18", "ga:lem:family-extended-rees-localization"): ("AP-14", "ga:lem:family-extended-rees-localization"),
    # AP-08/09 migrations; verify explicit historical aliases in the graph.
    ("AA-24", "aa:prz:integral-cusp-normalization"): ("AP-09", "aa:prz:integral-cusp-normalization"),
    ("AA-40", "aa:prz:integral-cusp-normalization"): ("AP-09", "aa:prz:integral-cusp-normalization"),
    ("ALG-04", "wn:dim-integral"): ("AP-09", "aa:cor:integral-dimension"),
    ("ALG-01", "tw:zariski-lemma"): ("AP-08", "tw:zariski-lemma"),
    ("ALG-01", "tw:weak-NS"): ("AP-08", "tw:weak-NS"),
    ("AA-23", "aa:def:krull-dimension"): ("AP-09", "aa:def:krull-dimension"),
    ("AA-39", "aa:def:krull-dimension"): ("AP-09", "aa:def:krull-dimension"),
    ("AA-23", "aa:cor:krull-height-local"): ("AP-09", "aa:cor:krull-height-local"),
    ("AA-23", "aa:tw:krull-quotient-primes"): ("AP-09", "aa:tw:krull-quotient-primes"),
    ("ALG-17", "ga:def:local-embedding-dimension"): ("AP-09", "ga:def:local-embedding-dimension"),
    ("ALG-16", "ga:def:proj-veronese"): ("AP-13", "ga:def:proj-veronese"),
    ("ALG-16", "ga:lem:proj-veronese-generation"): ("AP-13", "ga:lem:proj-veronese-generation"),
    ("ALG-16", "ga:def:proj-saturated-ideal"): ("AP-13", "ga:def:proj-saturated-ideal"),
    ("ALG-16", "ga:def:proj-hilbert-function"): ("AP-13", "ga:def:proj-hilbert-function"),
    ("ALG-16", "ga:thm:proj-hilbert-series"): ("AP-13", "ga:thm:proj-hilbert-series"),
    ("ALG-16", "ga:thm:proj-hilbert-polynomial"): ("AP-13", "ga:thm:proj-hilbert-polynomial"),
    ("ALG-16", "ga:cor:proj-hilbert-additivity"): ("AP-13", "ga:cor:proj-hilbert-additivity"),
    ("ALG-16", "ga:ex:proj-hilbert-hypersurface"): ("AP-13", "ga:ex:proj-hilbert-hypersurface"),
    ("ALG-16", "ga:lem:proj-graded-prime-filtration"): ("AP-13", "ga:lem:proj-graded-prime-filtration"),
    ("ALG-16", "ga:lem:proj-graded-noether-normalization"): ("AP-13", "ga:lem:proj-graded-noether-normalization"),
    ("AA-12", "aa:tw:radical-intersection-primes"): ("AP-01", "aa:tw:radical-intersection-primes"),
    ("AA-12", "aa:def:ideal-radical"): ("AP-01", "aa:def:ideal-radical"),
    ("AA-12", "aa:def:localization"): ("AP-02", "aa:def:localization"),
    ("AA-12", "aa:tw:localization-universal"): ("AP-02", "aa:tw:localization-universal"),
    ("AA-13", "aa:tw:hilbert-basis"): ("AP-03", "aa:tw:hilbert-basis"),
    ("AA-13", "aa:tw:noether-submodules-fg"): ("AP-03", "aa:tw:noether-submodules-fg"),
    ("AA-14", "aa:tw:nakayama-minimal-generators"): ("AP-04", "aa:tw:nakayama-minimal-generators"),
    ("AA-14", "aa:tw:nakayama-jacobson-general"): ("AP-04", "aa:tw:nakayama-jacobson-general"),
    ("AA-23", "aa:tw:krull-localization-primes"): ("AP-02", "aa:tw:prime-local-correspondence"),
    ("ALG-01", "tw:hilbert-basis"): ("AP-03", "aa:tw:hilbert-basis"),
    ("ALG-04", "lem:nakayama"): ("AP-04", "aa:tw:nakayama-local"),
    ("ALG-04", "tw:loc-up"): ("AP-02", "aa:tw:localization-universal"),
    ("ALG-04", "ga:def:prime-spectrum"): ("AP-01", "ga:def:prime-spectrum"),
}

# Actual rewritten source literals, independent from aliases under test.
AP_REWRITTEN = {
    ("ALG-19", "ALG-17", "ga:cor:local-regular-cm"): "AP-19",
    ("ALG-15", "ALG-04", "tw:dvr"): "AP-15",
    ("ALG-17", "ALG-04", "tw:dvr"): "AP-15",
    ("ALG-17", "ALG-15", "ga:thm:normal-local-dvr"): "AP-15",
    ("ALG-18", "ALG-17", "ga:def:local-rees"): "AP-14",
    ("ALG-18", "ALG-17", "ga:def:local-associated-graded"): "AP-14",
    ("ALG-17", "ALG-16", "ga:thm:proj-hilbert-polynomial"): "AP-13",
    ("ALG-18", "ALG-16", "ga:thm:proj-hilbert-polynomial"): "AP-13",
    ("ALG-19", "ALG-16", "ga:lem:proj-graded-prime-filtration"): "AP-13",
    ("ALG-24", "ALG-16", "ga:lem:proj-veronese-generation"): "AP-13",
    ("ALG-01", "AA-12", "aa:tw:radical-intersection-primes"): "AP-01",
    ("ALG-01", "AA-13", "aa:tw:hilbert-basis"): "AP-03",
    ("ALG-04", "AA-12", "aa:tw:localization-universal"): "AP-02",
    ("ALG-04", "AA-40", "aa:ch:integral-extensions"): "AP-07",
    ("ALG-04", "AA-38", "aa:tw:noether-normalization"): "AP-08",
}


def target_occurrence(literal):
    doc, label = literal.split("::", 1)
    return AP_TARGETS.get((doc, label), (doc, label))


def expected_owner(source, historical_target, label):
    literal = reading_literal(source, historical_target, label)
    doc, name = literal.split("::", 1)
    if historical_target == "ME-28" and name in {"thm:coarea-manifolds-28", "eq:coarea-manifolds-28"}:
        return "GMT-11"
    if historical_target == "ME-29" and name in {
        "def:rectifiable-29", "ex:lip-graph-29", "lem:rectifiable-union-29",
        "thm:rectifiable-decomposition-29",
    }:
        return "GMT-12"
    if historical_target == "ME-29" and name in {'lem:current-boundary-square-29', 'def:current-29'}:
        return "GMT-24"
    if historical_target == "ME-29" and name in {'def:current-29', 'ch:gmt17-bv-residual', 'lem:current-boundary-square-29'}:
        return "GMT-23"
    if historical_target == "ME-29" and name in {'eq:BV-coarea-full-29', 'thm:BV-coarea-full-29', 'ch:gmt17-bv-residual', 'lem:BV-smooth-levels', 'cor:BV-coarea-weighted-29', 'lem:current-boundary-square-29', 'def:current-29', 'thm:BV-layercake-29', 'lem:BV-level-meas-auditVI'}:
        return "GMT-22"
    if historical_target == "ME-29" and name in {'lem:BV-level-meas-auditVI', 'ch:gmt17-bv-residual', 'lem:current-boundary-square-29', 'def:current-29', 'lem:BV-smooth-levels', 'rem:dzety-bv', 'cor:BV-coarea-weighted-29', 'thm:BV-coarea-full-29', 'eq:BV-coarea-full-29', 'thm:BV-layercake-29'}:
        return "GMT-21"
    if historical_target == "ME-29" and name in {'lem:dg-ball-cut', 'thm:BV-coarea-full-29', 'lem:BV-smooth-levels', 'lem:dg-rectifiability', 'rem:dzety-bv', 'lem:dg-relative-isoperimetric', 'lem:dg-blowup', 'def:current-29', 'thm:de-giorgi-structure-29', 'ch:gmt17-bv-residual', 'lem:dg-density-identification', 'eq:BV-coarea-full-29', 'lem:current-boundary-square-29', 'lem:BV-level-meas-auditVI', 'thm:BV-layercake-29', 'cor:BV-coarea-weighted-29', 'lem:dg-density'}:
        return "GMT-20"
    if historical_target == "ME-29" and name in {'def:current-29', 'def:normal-BV-29', 'lem:BV-level-meas-auditVI', 'lem:dg-blowup', 'lem:essential-boundary-null-29', 'rem:dzety-bv', 'eq:gauss-green-BV-29', 'def:reduced-boundary-29', 'lem:BV-smooth-levels', 'lem:dg-ball-cut', 'lem:dg-density', 'lem:reduced-boundary-measurable-29', 'lem:current-boundary-square-29', 'def:measure-boundary-29', 'lem:dg-relative-isoperimetric', 'thm:de-giorgi-structure-29', 'ch:gmt17-bv-residual', 'thm:gauss-green-BV-29', 'thm:BV-coarea-full-29', 'cor:BV-coarea-weighted-29', 'lem:dg-density-identification', 'eq:BV-coarea-full-29', 'thm:BV-layercake-29', 'lem:dg-rectifiability'}:
        return "GMT-19"
    if historical_target == "ME-29" and name in {'lem:dg-density', 'thm:perimeter-compact-29', 'lem:dg-blowup', 'def:reduced-boundary-29', 'ex:cube-perimeter-29', 'lem:BV-smooth-levels', 'eq:BV-coarea-full-29', 'def:measure-boundary-29', 'lem:current-boundary-square-29', 'lem:reduced-boundary-measurable-29', 'def:normal-BV-29', 'lem:dg-density-identification', 'thm:smooth-perimeter-29', 'rem:dzety-bv', 'lem:perimeter-complement-29', 'thm:perimeter-lsc-29', 'lem:dg-rectifiability', 'lem:dg-relative-isoperimetric', 'lem:essential-boundary-null-29', 'thm:de-giorgi-structure-29', 'thm:BV-coarea-full-29', 'ch:gmt17-bv-residual', 'eq:gauss-green-BV-29', 'cor:BV-coarea-weighted-29', 'def:current-29', 'thm:BV-layercake-29', 'lem:dg-ball-cut', 'lem:BV-level-meas-auditVI', 'def:finite-perimeter-29', 'thm:gauss-green-BV-29'}:
        return "GMT-18"
    if historical_target == "ME-29" and name in {'lem:BV-translation-29', 'def:reduced-boundary-29', 'rem:dzety-bv', 'eq:BV-coarea-full-29', 'ex:cube-perimeter-29', 'lem:essential-boundary-null-29', 'lem:dg-density', 'thm:BV-layercake-29', 'lem:BV-level-meas-auditVI', 'def:current-29', 'lem:dg-blowup', 'lem:perimeter-complement-29', 'lem:BV-smooth-levels', 'def:normal-BV-29', 'def:measure-boundary-29', 'thm:smooth-perimeter-29', 'lem:dg-relative-isoperimetric', 'cor:BV-directional-translation-29', 'thm:perimeter-compact-29', 'eq:gauss-green-BV-29', 'lem:dg-ball-cut', 'thm:BV-coarea-full-29', 'thm:perimeter-lsc-29', 'thm:gauss-green-BV-29', 'thm:de-giorgi-structure-29', 'cor:BV-coarea-weighted-29', 'def:finite-perimeter-29', 'lem:dg-rectifiability', 'lem:BV-strict-approx', 'lem:dg-density-identification', 'lem:reduced-boundary-measurable-29', 'lem:current-boundary-square-29'}:
        return "GMT-17"
    if doc.startswith("AP-"):
        return doc
    return AP_TARGETS.get((doc, name), (canonical_owner(historical_target), name))[0]


def expected_label(literal):
    return target_occurrence(literal)[1]


def reading_literal(source, historical_target, label):
    # AP-18–21 now address the canonical KAT owners directly; historical
    # CAT alias tests and exact occurrence counts remain intact.
    if source in {"AP-18", "AP-19", "AP-20", "AP-21"} and historical_target in {"CAT-23", "CAT-24"}:
        return CAT_TO_KAT[historical_target] + "::" + label
    key = (source, historical_target, label)
    return AP_REWRITTEN.get(key, CURRENT_READING_LITERALS.get(key, historical_target)) + "::" + label


def canonical_owner(document):
    return ME_TO_GMT.get(document, ALGEBRA_CUTOVER.get(document, CAT_TO_KAT.get(document, document)))


def reference_status(literal, owner):
    return "alias_resolved" if literal.split("::", 1)[0] != owner else "external_resolved"


def assert_reference_targets(test, con, required):
    """Require exact status and actual label/entity ownership for each link."""
    for source, literal, target in required:
        with test.subTest(source=source, literal=literal, target=target):
            rows = con.execute(
                "SELECT status,target_document,target_entity FROM references_tex "
                "WHERE source_document=? AND target_label=? AND command='atlasref'",
                (source, literal),
            ).fetchall()
            test.assertTrue(rows)
            labels = con.execute(
                "SELECT entity_id FROM label_occurrences WHERE document_id=? AND name=?",
                (target, expected_label(literal)),
            ).fetchall()
            test.assertEqual(len(labels), 1)
            test.assertIsNotNone(labels[0][0])
            for status, owner, entity in rows:
                test.assertEqual(status, reference_status(literal, target))
                test.assertEqual(owner, target)
                test.assertEqual(entity, labels[0][0])

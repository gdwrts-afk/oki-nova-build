#!/usr/bin/env python3
"""
Allow legacy app domains (targetSdk <= 29) to pass selinux_hide's
/sys/fs/selinux/context check.

SUSFS' susfs_string_to_context_struct() rejects any type that matches a
"sus type"; for app UIDs that makes security_check_context() fail for
untrusted_app_25/27/29 and aborts zygote specialization.  These are stock
AOSP domains and must not be hidden.  Add an early pass-through to
orig_flow for them, keeping the hiding for KSU-added types.
"""
import re
import sys

p = "kernel_workspace/common/security/selinux/ss/services.c"
src = open(p, "r", encoding="utf-8", errors="replace").read()

pat = re.compile(
    r"(typdatum = symtab_search\(&pol->p_types, scontextp\);\s*\n"
    r"[ \t]*if \(typdatum && !typdatum->attribute\) \{\s*\n)"
    r"([ \t]*)if \(likely\(susfs_is_sus_type_rcu\(typdatum->value\)\)\)"
)

m = pat.search(src)
if not m:
    sys.exit("pattern not found in " + p)

ind = m.group(2)
inject = (
    f'{ind}if (!strcmp(scontextp, "untrusted_app_25") ||\n'
    f'{ind}    !strcmp(scontextp, "untrusted_app_27") ||\n'
    f'{ind}    !strcmp(scontextp, "untrusted_app_29"))\n'
    f'{ind}\tgoto orig_flow;\n'
)

out = pat.sub(lambda mm: mm.group(1) + inject + mm.group(2) + "if (likely(susfs_is_sus_type_rcu(typdatum->value)))", src, count=1)
if out == src:
    sys.exit("substitution failed")
if out.count("untrusted_app_25") != src.count("untrusted_app_25") + 1:
    sys.exit("unexpected match count")

open(p, "w", encoding="utf-8").write(out)
print("patched legacy domain pass-through in", p)

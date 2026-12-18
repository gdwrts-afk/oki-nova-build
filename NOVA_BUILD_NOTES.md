# OKI 6.6.89 + SukiSU-Nova builtin-new + SUSFS — build notes

Trigger the workflow: Actions -> "6.6.89 欧加真OKI内核快速构建" -> Run workflow

Inputs:
- ksu_type: sukisu
- susfs_enable: true
- kpm_enable: false
- lz4_enable: true
- lz4kd_enable: false
- bbr_enable: false
- droidspaces_enable: false
- better_net: false
- adios_enable: true
- rekernel_enable: false
- baseband_guard: true
- ccache_update: false
- ccache_debug: false
- kernel_suffix: (leave empty)

Result: AnyKernel3_SukiSUNova_<ver>_6.6_android15-8-....zip (also attached to a GitHub Release).

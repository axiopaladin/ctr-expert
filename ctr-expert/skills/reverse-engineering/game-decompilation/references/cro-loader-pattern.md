# CRO Loader Stub Pattern for Incremental Development

## Overview

When building a decompilation project incrementally, it's useful to create a CRO loader interface with stub implementations that compile but don't do anything yet. This allows the codebase to build successfully while you work on other components.

## Pattern

### 1. Header File (`cro_loader.h`)

```c
#ifndef CRO_LOADER_H
#define CRO_LOADER_H

#include <3ds.h>
#include <stdbool.h>

/* CRO Module Status */
typedef enum {
    CRO_STATUS_UNLOADED = 0,
    CRO_STATUS_LOADING = 1,
    CRO_STATUS_LOADED = 2,
    CRO_STATUS_ERROR = 3
} CroStatus;

/* CRO Module Information */
typedef struct {
    char name[32];
    char path[256];
    CroStatus status;
    void *handle;
    u32 load_address;
    u32 size;
    bool (*init_func)(void *);
    void (*cleanup_func)(void *);
} CroModule;

/* Function declarations */
int cro_loader_init(void);
int cro_load_module(const char *path, CroModule *module);
int cro_init_module(CroModule *module);
int cro_cleanup_module(CroModule *module);
CroModule *cro_get_module(const char *name);
CroModule *cro_get_module_by_handle(void *handle);

#endif /* CRO_LOADER_H */
```

### 2. Implementation File (`cro_loader.c`)

```c
#include "cro_loader.h"
#include <stdio.h>
#include <string.h>

/* Global CRO module table */
#define MAX_CRO_MODULES 16
static CroModule g_cro_modules[MAX_CRO_MODULES];
static int g_cro_module_count = 0;

int cro_loader_init(void) {
    memset(g_cro_modules, 0, sizeof(g_cro_modules));
    g_cro_module_count = 0;
    return 0;
}

int cro_load_module(const char *path, CroModule *module) {
    (void)path;
    (void)module;
    
    /* TODO: Implement in Phase 3+ */
    if (module) {
        module->status = CRO_STATUS_ERROR;
        return -1;
    }
    return -1;
}

int cro_init_module(CroModule *module) {
    (void)module;
    
    /* TODO: Implement in Phase 3+ */
    return -1;
}

int cro_cleanup_module(CroModule *module) {
    (void)module;
    
    /* TODO: Implement in Phase 3+ */
    return -1;
}

CroModule *cro_get_module(const char *name) {
    (void)name;
    
    /* TODO: Implement in Phase 3+ */
    return NULL;
}

CroModule *cro_get_module_by_handle(void *handle) {
    (void)handle;
    
    /* TODO: Implement in Phase 3+ */
    return NULL;
}
```

### 3. Integration in Main Boot Sequence

```c
#include "cro_loader.h"

typedef enum {
    BOOT_PHASE_EARLY_INIT = 0,
    BOOT_PHASE_MEMORY_SETUP = 1,
    BOOT_PHASE_CORE_INIT = 2,
    BOOT_PHASE_CRO_LOADING = 3,
    BOOT_PHASE_READY = 4
} BootPhase;

static BootPhase g_boot_phase = BOOT_PHASE_EARLY_INIT;

static void boot_init(void) {
    g_boot_phase = BOOT_PHASE_MEMORY_SETUP;
    printf("[BOOT] Memory setup phase\n");
    
    if (cro_loader_init() != 0) {
        printf("[BOOT] WARNING: CRO loader init failed\n");
    }
    
    g_boot_phase = BOOT_PHASE_CORE_INIT;
    printf("[BOOT] Core initialization phase\n");
}

static void boot_load_cro_modules(void) {
    g_boot_phase = BOOT_PHASE_CRO_LOADING;
    printf("[BOOT] CRO loading phase\n");
    
    /* TODO: Load CRO modules in Phase 3+ */
    
    g_boot_phase = BOOT_PHASE_READY;
    printf("[BOOT] Boot complete, game ready\n");
}
```

## Benefits

1. **Buildable codebase**: The code compiles and links successfully even though CRO loading is stubbed
2. **Clear interface**: The header defines the exact interface needed for full implementation
3. **Boot sequence tracking**: Boot phases can be tracked and logged for debugging
4. **Easy to test**: Can test the boot sequence without actual CRO files
5. **Clear TODO markers**: Implementation can be added incrementally

## Key Points

- Use `(void)param;` to suppress unused parameter warnings
- Return error codes (-1) for stub functions
- Include boot phase tracking for debugging
- Document the pattern in code comments for future implementation

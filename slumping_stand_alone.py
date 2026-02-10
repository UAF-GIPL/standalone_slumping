#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 12:49:34 2025

@author: akhsanulislam
"""


from functions_standalone import slumping_standalone
from functions_standalone import loading_inputs


# %%

[x,z,ne_layer,mcr]=loading_inputs()

# %%


# =============================================================================
# standalone slumping
z=slumping_standalone(x,z, mcr,ne_layer, animation=1)# not permafrost line, frozen line

# =============================================================================

# %%

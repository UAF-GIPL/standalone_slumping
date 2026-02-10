#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 11:48:37 2025

@author: akhsanulislam
"""

import numpy as np
import matplotlib.pyplot as plt


#%%


def loading_inputs():
    x=np.loadtxt('x.csv',delimiter=',')
    z=np.loadtxt('z.csv',delimiter=',')
    ne_layer=np.loadtxt('z.csv',delimiter=',')-1.5 # melting line
    mcr=np.loadtxt('mcr.csv',delimiter=',')

    
    return x,z,ne_layer,mcr

def slumping_standalone(x,z,mcr,mline,animation=0):
    q=50000 # number of loops 
    z0=z.copy()
    # vol_reduction=0.99
    nx=x.size
    max_slumping=0.3

    slope=np.zeros((nx,1)) # slope of the profile
    z_inter=np.zeros((nx,5000))
    slumping_index_store=np.zeros((1,5000))


    break_condition=1
    # reduction_applied=0
    skip=np.zeros((2,1))
    for i in range(0,np.size(x)-1):
        slope[i+1]=(z[i]-z[i+1])/(x[i]-x[i+1]) # from point B to point C 
    slope=np.squeeze(slope) # slope is from point A to B
    delta_slope=mcr-slope
    initialization_point=np.argmin(delta_slope,axis=0)    

    slumping_counter=1
    break_condition=x[mcr<(slope-.0005)].size
    if break_condition==0:
        slumping_counter=0

    counter=1


        
    while (break_condition>0) and (skip[0]<1) and counter<q-3:

        for i in range(0,np.size(x)-1):
            slope[i+1]=(z[i]-z[i+1])/(x[i]-x[i+1]) # from point B to point C 
        slope=np.squeeze(slope) # slope is from point A to B
        
        break_condition=x[mcr<(slope-.0005)].size
        
        if break_condition==0:
            break
            
        
        delta_slope=mcr-slope    
        slumping_index=np.argmin(delta_slope,axis=0)
        
        if skip[0]==1:
            slumping_index=np.where(delta_slope<0)[0][0]
    

        # point A
        ax=x[slumping_index+1]
        ay=z[slumping_index+1]
        
        #point B
        bx=x[slumping_index]
        by=z[slumping_index]
        
        # point C
        cx=x[slumping_index-1]
        cy=z[slumping_index-1]
        
        # point D
        dx=x[slumping_index-2]
        dz=z[slumping_index-2]
        
        # find the unknowns
        
        # allowed drop of point B
        drop=np.zeros((3,1))
        drop[0]=max_slumping; # allowed maximum drop
        drop[1]=(ax-bx)*(mcr[slumping_index+1]-0.05)
        # slope[]
        
        drop[2]=np.minimum(drop[0],drop[1]) # maximum allowed drop
        
       
        # new points
        # slope[slumping_index-1], slope[slumping_index], slope[slumping_index+1]
        
        # point b
        by2=np.squeeze(by-drop[2])
        
        if by2<mline[slumping_index]:
            by2=mline[slumping_index]
        
        
        A0=(by*(ax-cx)+cy*(bx-dx)) # previous area


        A1=by2*(ax-cx)
        cy2=np.squeeze((A0-A1)/(bx-dx))
        if np.abs(by-by2)<0.05:
            skip[0]=1
        if np.abs(cy-cy2)<0.05:
            skip[1]=1
        # update grid points
        z[slumping_index]=by2
        z[slumping_index-1]=cy2
        z_inter[:,counter]=z.copy()
        slumping_index_store[0,counter]=slumping_index
        counter=counter+1
    delay=.1    
    a=370
    b=390

    if animation==1:
        plt.figure(figsize=(8, 3), dpi=200)
        ax=plt.gca()
        for k in range(1,counter-2,5):
    
            plt.clf()
        
        
            plt.plot(x,z_inter[:,k],'-k', linewidth=0.3)
            plt.plot(x,mline,'-k', linewidth=0.3)
    
            
            slumping_index=slumping_index_store[0,k].astype(int)
            
            plt.scatter(x[slumping_index],z_inter[slumping_index,k],10, color='k')
            plt.plot(x,z0, '--r',alpha=0.2,linewidth=1)
            plt.fill_between(x, z_inter[:,k], mline,color='r', alpha=0.5, label='thawed')
            plt.fill_between(x, z_inter[:,k]*0-6, mline,color='b', alpha=0.5, label='frozen')
    
            # plt.fill_between(x, mline*0-6, mline,color='b', alpha=0.5, label='frozen')
            plt.legend(fontsize=6)
    
        
            plt.axis('equal')    
            plt.xlim([a,b])
            plt.ylim([-4,7])
            plt.xlabel( ' [m]', alpha=0.3, fontsize=6)
            plt.ylabel( ' [m]', alpha=0.3, fontsize=6)    
            plt.tick_params(axis='both', which='major', labelsize=4)
            # # for spine in ax.spines.values():
            #     # spine.set_visible(False)
            #     # spine.set_alpha(0.3)
            #     # spine.set_linewidth(1)
            plt.pause(delay)
            delay=0.1

    return z

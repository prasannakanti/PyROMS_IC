import xarray as xr
import xesmf

def regrid_GLBy(fld, method='nearest_s2d'):
    coords = xr.open_dataset('/home/prasanna/pyroms/examples/Yellow_Sea/INDO_1_12deg_grd.nc')
    print("c:",coords)
    coords = coords.rename({'lon_rho': 'lon', 'lat_rho': 'lat'})
    gsource = xr.open_dataset('Godas_IO_uvsshts_Jan.nc')

    gsource=gsource.rename({'xt_ocean':'lon','yt_ocean':'lat'})
#    gsource=gsource.rename_dims({'xu_ocean':'lon'})
#    gsource=gsource.rename_vars({'xu_ocean':'lon'})
#    gsource=gsource.rename_dims({'xt_ocean':'lon'})
#    gsource=gsource.rename_vars({'xt_ocean':'lon'})
#    gsource=gsource.rename_dims({'yt_ocean':'l'})
#    gsource=gsource.rename_vars({'xt_ocean':'lon'})

#    gsource=gsource.rename_dims({'xt':'lon'})
#    gsource=gsource.rename_vars({'xt':'lon'})

    #print("lon:",gsource['lon'])


  #  gsource['longitude']=gsource['xu_ocean']
  #  gsource['longitude']=gsource['xt_ocean']
  #  gsource['longitude']=gsource['xt']
    regrid = xesmf.Regridder(
        gsource,
        coords,
        method=method,
        periodic=False,
      #  filename='',
        reuse_weights=False
    )
    tdest = regrid(fld)
    return tdest

from pyproj import CRS, Proj

def factor_combinado(lon, lat, h, crs_proyectado):

    # Crear objeto Proj
    sistema = CRS.from_epsg(crs_proyectado)
    proj = Proj(sistema)

    # Obtener factores en el punto
    factors = proj.get_factors(lon, lat)

    # Factor de escala de la proyección
    k_proy = factors.meridional_scale

    # Radio Tierra
    R = 6378137

    # Factor de altura
    k_alt = R / (R + h)

    # Factor combinado
    k_total = k_proy * k_alt

    return k_total, k_proy, k_alt
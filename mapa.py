import geopandas as gpd
import folium

def cargar_shapefile(ruta):
    # Geopandas lee el archivo .shp
    gdf = gpd.read_file(ruta)
    # Es necesario asegurar que el mapa esté en coordenadas WGS 84 (EPSG:4326) para Folium
    if gdf.crs is None:
        gdf.set_crs("EPSG:4326", inplace=True)
    elif gdf.crs != "EPSG:4326":
        gdf = gdf.to_crs("EPSG:4326")
    return gdf



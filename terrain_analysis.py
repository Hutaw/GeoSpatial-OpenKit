import numpy as np
import rasterio


def compute_terrain_metrics(dem_path: str, output_slope_path: str) -> dict:
    """
    Calculate terrain slope (in degrees) and basic elevation summary
    from a single-band GeoTIFF Digital Elevation Model (DEM).
    """
    with rasterio.open(dem_path) as src:
        elevation = src.read(1).astype(np.float32)
        profile = src.profile.copy()
        res_x, res_y = src.res

        if src.nodata is not None:
            elevation = np.where(elevation == src.nodata, np.nan, elevation)

    # Compute gradients along x and y axes
    dy, dx = np.gradient(elevation, res_y, res_x)
    slope_rad = np.arctan(np.sqrt(dx**2 + dy**2))
    slope_deg = np.degrees(slope_rad)

    profile.update(dtype=rasterio.float32, count=1, nodata=np.nan)
    with rasterio.open(output_slope_path, "w", **profile) as dst:
        dst.write(slope_deg.astype(np.float32), 1)

    return {
        "min_elevation_m": float(np.nanmin(elevation)),
        "max_elevation_m": float(np.nanmax(elevation)),
        "mean_slope_deg": float(np.nanmean(slope_deg)),
    }


if __name__ == "__main__":
    print("GeoSpatial-OpenKit Terrain Module Ready.")

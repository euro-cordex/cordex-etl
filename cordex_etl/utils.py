

def rechunk(ds, refvar=None, chunksize=100):
    """Naive rechunking along time"""
    if refvar is None:
        refvar = [var for var in ds.data_vars if "time" in ds[var].dims][0]
    chunksize = int(ds[refvar].sizes["time"] * chunksize * 1024**2 / ds[refvar].nbytes)
    chunks = {dim: chunksize if dim == "time" else -1 for dim in ds.dims}
    print(f"Rechunking to {chunks}")
    return ds.chunk(chunks)


def clean_attributes(ds):
    """Clean up attributes in the dataset."""
    attrs_to_remove = [
        "variable_id",
        "table_id",
        "tracking_id",
        "CORDEX_domain",
    ]
    for attr in attrs_to_remove:
        if attr in ds.attrs:
            del ds.attrs[attr]
    for attr in list(ds.attrs):
        if attr.startswith("intake_esm_"):
            del ds.attrs[attr]
    return ds


def preprocess_dataset(ds):
    """Preprocess the dataset by cleaning attributes and other operations."""
    ds = clean_attributes(ds)
    ds = rechunk(ds)
    # Add other preprocessing steps here if needed
    return ds
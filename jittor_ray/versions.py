"""Runtime contract for the supported Ray wheel."""

RAY_VERSION = "2.48.0"
RAY_COMMIT = "03491225d59a1ffde99c3628969ccf456be13efd"
CORE_COMMIT = "92efde5bfc62848c13f9512ad85567c223f8bb7d"


def verify_ray(ray):
    if (ray.__version__, getattr(ray, "__commit__", None)) != (RAY_VERSION, RAY_COMMIT):
        raise RuntimeError(f"Expected Ray {RAY_VERSION} at {RAY_COMMIT}")

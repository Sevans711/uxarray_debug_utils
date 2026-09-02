"""
Purpose: utils related to benchmarking
"""
import tracemalloc


def peak_allocated(build):
    """Bytes held at the high-water allocation point during build()."""
    if tracemalloc.is_tracing():
        raise RuntimeError("tracemalloc is already tracing")

    tracemalloc.start(1)
    try:
        build()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return peak

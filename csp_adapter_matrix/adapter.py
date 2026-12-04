"""Matrix CSP adapter using chatom's Matrix backend."""

from chatom.csp import BackendAdapter
from chatom.matrix import MatrixBackend, MatrixConfig

__all__ = ("MatrixAdapter",)


# chatom declares BackendAdapter conditionally: a placeholder function when csp is
# missing, the real class otherwise. csp is a hard dependency here, so it is always
# the class at runtime, but ty sees the union of both branches.
class MatrixAdapter(BackendAdapter):  # ty: ignore[invalid-base]
    """CSP adapter for Matrix, wrapping chatom's Matrix backend.

    ``subscribe()`` returns a time series of incoming messages and ``publish()``
    sends them, in encrypted and unencrypted rooms. ``config.store_path`` must
    name a directory on local disk for the device's keys and login session.
    """

    def __init__(self, config: MatrixConfig):
        super().__init__(MatrixBackend(config=config))

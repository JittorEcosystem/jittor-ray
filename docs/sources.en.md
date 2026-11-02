# Sources and licenses

[中文](sources.md)

Official source: [Ray 2.48.0](https://github.com/ray-project/ray/tree/03491225d59a1ffde99c3628969ccf456be13efd), commit `03491225d59a1ffde99c3628969ccf456be13efd`.

`upstream/snapshot/` preserves official tests, configuration and Apache-2.0 license bytes. `upstream/lock.json` records each SHA256, runtime source hashes, selected nodes and official example paths. `python tools/support_matrix.py` verifies the snapshot.

Accelerate includes the official test tree. Ray includes the selected AIR tensor and Train checkpoint/utility tests and their official fixture files. The task catalog spans Data, Train, Tune, Serve and RLlib examples.

# Exact build dependencies

The exact adapters include Endstone private Bedrock headers. Those headers require the same transitive SDK dependencies used by Endstone itself.

`conanfile.py` pins the dependency versions for Endstone 0.11.18, including fmt 11.1.4 and standalone Asio 1.38.2. The private SDK build uses C++23. `scripts/build_exact.py` configures the public Endstone Cloudsmith remote, installs the graph with Conan 2, and passes the generated CMake toolchain into the exact BDS 1.26.71 build.

This replaces manual include-directory guessing. Missing headers such as `boost/functional/hash.hpp` and `entt/entt.hpp` are supplied by their package targets.

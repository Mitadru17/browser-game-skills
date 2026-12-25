# 61–125 · Advanced rendering and scene techniques

Pick one failure, freeze the scene and compare a moving route as well as a still. Record backend, pass cost and what the cheap path preserves. Each entry names an intervention, an inspection point and a way to reduce complexity. Some require custom shaders, compute support, a bake or offline tools. Confirm support on the actual renderer before promising a feature.

## Light transport and reflections

61. **Screen-space global illumination.** Reconstruct nearby positions from depth and integrate visible diffuse bounce. Move a bright card offscreen to expose missing energy. Use baked irradiance at the edges or skip the screen pass.
62. **Irradiance volumes.** Interpolate precomputed low-frequency lighting in occupied space. Walk a character through a doorway and inspect bright leaks. Split probes by room if dense sampling costs too much.
63. **Dynamic diffuse global illumination.** Refresh a rotating subset of visibility-aware probes after moving a light. Test stale lighting behind a door. Reduce update radius or bake the indirect component.
64. **Spherical harmonics.** Encode low-frequency directional irradiance for cheap evaluation on moving objects. Rotate a neutral sphere to check coefficient space. Use fewer bands or hemispherical fill for distant objects.
65. **Bent normals.** Bake the least occluded direction alongside ambient visibility to orient skylight in recesses. Check an overhang from below. Drop the extra vector and retain scalar AO on small props.
66. **Specular occlusion.** Attenuate implausible environment reflections in sheltered spaces using visibility and roughness. Check glossy corners at grazing angles. Use local probe influence masks when extra visibility data is unavailable.
67. **Box-projected local reflections.** Intersect the reflected ray with a room proxy and sample from the capture origin toward the intersection. Check near-wall motion. Disable correction outdoors or when the proxy no longer fits.
68. **Hierarchical reflection tracing.** Traverse coarse depth mips before refining candidate hits. Inspect a thin rail against the sky for missed intersections. Reduce ray steps and rely on the environment for uncertain hits.
69. **Stochastic glossy reflections.** Jitter rays according to microfacet roughness and filter across frames. Check a moving glossy sign for ghost images. Use prefiltered probes when history is unreliable.
70. **Area lights with linearly transformed cosines.** Approximate broad rectangular highlights on glossy surfaces. Rotate the emitter to inspect sidedness and lookup-table conventions. Bake static contribution or use a reflection card.
71. **Photometric light profiles.** Map angular intensity data to a fixture with correct axis and units. Check a wall footprint at two distances. For small lamps bake a cookie with a similar distribution.
72. **Shadow caching.** Reuse maps until a light, relevant caster or projection changes. Animate a door on the edge of the frustum and inspect invalidation. Fall back to a stable lower-resolution dynamic region.
73. **Variance shadow filtering.** Filter depth moments and estimate visibility. Look for light bleeding between overlapping blockers. Clamp numerical variance and compare with a simpler depth comparison filter.

## Weather, terrain and vegetation

74. **Atmospheric scattering tables.** Precompute transmittance and sky radiance over height and view angle. Check sunrise from sea level and a ridge. Replace with a few interpolated sky gradients on constrained devices.
75. **Multiple scattering approximation.** Add low-frequency bounced atmospheric light without washing out the sun disc. Compare shadow colour at dusk. A time-indexed ambient ramp can approximate the same transition.
76. **Froxel lighting.** Integrate scattering in frustum-aligned volume cells. Test banding near the camera and leaks through walls. Lower depth slices or restrict volumetrics to visible rooms.
77. **Volumetric cloud marching.** Integrate density along view rays with early exit when transmittance is negligible. Fly across the horizon and check temporal noise. Replace distant clouds with layered sky textures.
78. **Cloud shadow projection.** Advect a low-frequency sun attenuation mask in world space. Compare cloud movement and shadow direction. Use a single slowly scrolling mask when a full volume is excessive.
79. **Day–night blending.** Drive sky, main direction, probes, fog and emissive schedules from one continuous clock. Scrub midnight and the sun crossover. Interpolate baked states instead of capturing probes every frame.
80. **Precipitation occlusion.** Use a shelter height map or indoor volumes to suppress rain. Cross a covered bridge and inspect the lower deck. Simple tagged interior zones work where vertical overlap is limited.
81. **Snow accumulation.** Blend by upward exposure, shelter, slope and melt history. Inspect ledges and underside faces. Store persistent trails in a small local mask or omit deformation.
82. **Procedural weathering.** Drive oxidation and staining by water paths, exposure and material boundaries. Compare protected and exposed faces. Bake a reusable mask for stable props rather than evaluating many noise layers at runtime.
83. **Adaptive terrain tessellation.** Increase actual surface subdivisions where displacement changes the silhouette. Check neighbouring patch boundaries during approach. In browser renderers without tessellation stages use prebuilt mesh grids with stitched edges.
84. **Geometry clipmaps.** Centre nested terrain grids around the viewer and refresh newly exposed strips. Inspect grid snapping and seams on a diagonal crossing. Use static terrain chunks for compact maps.
85. **Slope and altitude biomes.** Blend normalized rock, soil and grass weights with local erosion and height masks. Check that texture transitions do not form contour stripes. Bake weight maps to reduce sample count.
86. **Interactive vegetation.** Combine slow wind with bending from a local interaction field. Pin roots and sample consistent positions in shadow passes. Replace distant simulation with shared phase offsets and disable contact bending.

## Water, particles and deformation

87. **Spectral ocean synthesis.** Evaluate wind-driven spectra in frequency space and reconstruct waves on a tiled grid. Look for repeated crests and horizon seams. Replace with a few directional waves near modest shorelines.
88. **Shallow-water height fields.** Integrate local surface height and flow on a bounded grid. Check stability when time or grid spacing changes. Use substeps or a damped ripple texture for cosmetic interaction.
89. **Signed shoreline distance.** Sample distance to a coast to align receding foam. Test coves and thin piers. Bake the field for static shorelines or approximate it from depth near the viewer.
90. **Underwater extinction.** Attenuate channels by travel distance and add in-scattering in the same working space. Inspect transitions on both sides of the water plane. A depth-tinted fog curve can serve shallow pools.
91. **Projected caustic focusing.** Vary intensity with wave convergence and receiver visibility. Check clipped peaks and dark interiors. Use a precomputed animation when derivative evaluation is too expensive.
92. **Foam advection.** Carry foam by surface velocity and decay it independently of generation. Reset stale history after camera or grid jumps. Replace local flow simulation with a short-lived wake ribbon.
93. **GPU particle integration.** Update independent particles in compute buffers or ping-pong textures. Bound allocation and validate inactive slots. Avoid synchronous readback. Reduce to instanced CPU-controlled particles on unsupported backends.
94. **Indirect particle drawing.** Compact surviving indices and issue an indirect draw where supported. Check counter resets after empty frames. Use bounded instance counts and a simple active list for smaller effects.
95. **Vector-field motion.** Sample a spatial velocity field to guide wisps around an object. Inspect boundaries and motion under changing frame rates. Use one analytic vortex when memory bandwidth dominates.
96. **Flipbook motion interpolation.** Warp between neighbouring effect frames using stored flow vectors. Check seams at the loop boundary. Blend adjacent frames directly if vectors distort silhouettes.
97. **Soft-body approximation.** Solve a small constraint cage, then skin the visible mesh to it. Test sudden impacts and restoration at rest. Use authored blend shapes when physical response does not affect gameplay.
98. **Fracture clustering.** Precompute breakable pieces, activate only connected regions affected by the event and separate interactive debris. Check collider removal on reset. Replace tiny fragments with particles.
99. **Vertex animation textures.** Encode positions and normals over time with a stable vertex index. Test coordinate range, bounds and interpolation. Use far impostors if vertex texture fetch is unavailable or wasteful.

## Characters, materials and scene detail

100. **Hair cards.** Align visible clumps with growth and silhouette, vary depth and preserve alpha coverage. Check backlighting and grazing angles. Merge distant cards into opaque shaped masses.
101. **Dual-lobe hair highlights.** Offset two elongated reflections along a strand tangent to imply fibre structure. Rotate a narrow light to diagnose flipped tangents. Drop the secondary lobe at distance.
102. **Skin diffusion profiles.** Blur diffuse light across nearby skin samples with channel-dependent width. Reject boundaries by depth and material ID. Compare ears and eyelids. Use a preintegrated diffuse lookup on low tier.
103. **Preintegrated skin shading.** Index a lookup using lighting angle and local curvature. Check the response under changing scale and avoid smoothing specular pores. Use a controlled wrap term for tiny characters.
104. **Corneal highlights and iris depth.** Separate the wet outer response from the recessed iris. Check highlight motion and gaze from both eyes. Use a stylized painted glint at small projected sizes.
105. **Expression-driven wrinkle maps.** Blend normal details using facial weights and region masks. Inspect simultaneous smile and blink poses. Keep only the highest-value creases or bake into key shapes.
106. **Pose-space correction.** Drive corrective shapes from joint angle combinations. Test intermediate and mirrored poses, especially shoulders. Fix poor skinning weights first and remove tiny corrections at distance.
107. **Cloth constraints.** Anchor a low-resolution cloth mesh and limit stretch and collision penetration. Test sprint, turn, teleport and pause. Replace distant solving with a short baked cycle.
108. **Distance-field outlines.** Measure signed edge distance and set line width in screen units. Inspect thin strokes under zoom and high density. Use preoutlined sprites when scale is fixed.
109. **Matcap shading.** Sample a material capture with view-space normals for illustrative preview surfaces. Orbit the camera to expose lighting that follows the eye. Use a small ramp for consistent world lighting.
110. **Material layering by masks.** Blend base paint, exposed substrate and local wetness by physically motivated order. Check each lobe separately and preserve normal orientation. Bake stable regions into packed maps.
111. **Anisotropic texture footprints.** Estimate projected footprint direction from derivatives for custom filters. Inspect a moving road at grazing angles. Use the hardware sampler when custom taps cost more than they save.
112. **Impostor atlases.** Render directional views of distant props and choose or blend the nearest views at runtime. Check a slow orbit for switching pops. Use a constrained billboard in fixed-camera scenes.

## Reconstruction, GPU scheduling and final output

113. **Velocity dilation.** Pick trustworthy foreground motion for uncovered edge pixels. Check a fast weapon against a wall for stretched history. Fall back to current samples at ambiguous edges.
114. **Reactive masks.** Reduce temporal dependence for newly bright particles, water highlights and transparent effects. Inspect a moving flare for blur and residual shimmer. Exclude unstable layers from accumulation when possible.
115. **Disocclusion rejection.** Compare reprojected depth, surface direction and identity before accepting a previous sample. Pan past a fence. Reject history conservatively where motion data is missing.
116. **Neighbourhood history clipping.** Bound previous colour using local current-frame statistics in a common exposure space. Inspect a bright sign passing through darkness. Cap blend weight when the local colour range changes rapidly.
117. **Temporal upsampling.** Combine a low-resolution jittered input with valid history at display resolution. Check subpixel lines, resize and cuts. Switch to spatial scaling when reliable motion vectors are unavailable.
118. **Contrast-adaptive sharpening.** Increase detail selectively where local contrast is weak and bound overshoot. Inspect dark hair against bright sky. Remove sharpening if it magnifies unresolved noise.
119. **Depth pyramid occlusion.** Test conservative projected bounds against a compatible min or max depth hierarchy. Validate reversed depth and camera cuts. Retain uncertain objects and rely on ordinary frustum culling for sparse scenes.
120. **Clustered lighting.** Bin visible local lights into spatial regions and shade only relevant lists. Stress the densest intersection and detect overflow. Limit contributors or bake distant fixtures when lists become expensive.
121. **GPU-driven instancing.** Compact visible transforms and batch compatible materials. Verify per-instance colour, bounds and picking IDs after culling. Use CPU spatial batches where indirect work is unsupported.
122. **Transient target reuse.** Draw a lifetime diagram and pool compatible textures with disjoint use. Check resize, stale bindings and persistent history separately. Disable aliasing during diagnosis.
123. **Asynchronous shader warmup.** Prepare critical material variants during a natural transition and retain a fallback until ready. Measure cold first contact. Strip redundant feature combinations before widening the warmup set.
124. **Local exposure.** Shape adaptation from a spatially filtered luminance field. Move through a bright doorway and inspect halos around characters. Prefer a bounded global exposure when local contrast is unstable.
125. **Cinematic colour matching.** Match neutral values and midtones across a reference sequence before applying a creative look. Validate a gradient, bright emissive, skin and gameplay colours in the output gamut. Keep a neutral transform for precise palette work.

## Stress route

Cross a wet street from a dark interior into sunlight, move behind a pillar, pass a bright moving object, then cut to a second camera. Repeat on the lowest supported tier. Save one ordinary frame, the worst transition, raw frame intervals and a list of invalidated histories. Remove any effect that obscures the next action. When no build is available label this as a proposed test.

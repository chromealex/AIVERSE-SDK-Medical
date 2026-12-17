if(AIVERSE_BUILD_MEDICAL_SDK AND TARGET aiverse_editor_core)
    set(body_assets "${CMAKE_CURRENT_SOURCE_DIR}/tools/modeling/assets")
    add_custom_command(OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/BodyParts3D.inc"
        COMMAND "${CMAKE_COMMAND}" "-DSRC=${body_assets}/BodyParts3D.bin"
            "-DOUT=${CMAKE_CURRENT_BINARY_DIR}/BodyParts3D.inc" -P "${body_assets}/embed.cmake"
        DEPENDS "${body_assets}/BodyParts3D.bin" "${body_assets}/embed.cmake" VERBATIM)
    add_library(aiverse_medical_core STATIC "${CMAKE_CURRENT_BINARY_DIR}/BodyParts3D.inc" tools/modeling/Anatomy.cpp tools/modeling/TeachingBody.cpp
        tools/modeling/VolumeComparison.cpp tools/modeling/VolumeRegistration.cpp tools/modeling/Segmentation.cpp tools/modeling/MedicalImport.cpp tools/modeling/VolumeRenderer.cpp)
    target_sources(aiverse_medical_core PRIVATE tools/medical-sdk/Motion.cpp tools/medical-sdk/Rehab.cpp tools/medical-sdk/Sensors.cpp tools/modeling/AnatomyRig.cpp tools/modeling/Vital.cpp tools/modeling/AnatomyAtlas.cpp)
    target_sources(aiverse_medical_core PRIVATE tools/medical-sdk/SoftBody.cpp tools/medical-sdk/Haptic.cpp
        tools/medical-sdk/Patient.cpp tools/medical-sdk/PatientSignals.cpp
        tools/medical-sdk/Hospital.cpp tools/medical-sdk/HospitalExample.cpp
        tools/medical-sdk/FacilityFlow.cpp tools/medical-sdk/SimulationLab.cpp tools/medical-sdk/Synthetic.cpp)
    # The pinned host takes a virtual nav::Source. Newer 5.0 hosts use
    # a concept and borrow the concrete floor adapter directly.
    include(CheckCXXSourceCompiles)
    include(CMakePushCheckState)
    cmake_push_check_state(RESET)
    set(CMAKE_REQUIRED_INCLUDES "${CMAKE_CURRENT_SOURCE_DIR}")
    check_cxx_source_compiles([=[
        #include "engine/nav/NavMesh.h"
        int main() { return sizeof(aiverse::nav::Source*) == 0; }
    ]=] AIVERSE_MEDICAL_NAV_SOURCE_BASE)
    cmake_pop_check_state()
    if(AIVERSE_MEDICAL_NAV_SOURCE_BASE)
        set_property(SOURCE tools/medical-sdk/Hospital.cpp APPEND PROPERTY
            COMPILE_DEFINITIONS AIVERSE_MEDICAL_NAV_SOURCE_BASE)
    endif()
    target_link_libraries(aiverse_medical_core PRIVATE AIVERSE::lib_navmesh AIVERSE::lib_reservations)
    target_link_libraries(aiverse_medical_core PRIVATE AIVERSE::lib_narrative_graphs AIVERSE::lib_lip_sync)
    target_link_libraries(aiverse_medical_core PRIVATE AIVERSE::vivid_human AIVERSE::MotionWeave AIVERSE::cloth box3d::box3d)
    if(AIVERSE_PLATFORM STREQUAL "macos")
        find_path(MEDICAL_LZ4_INCLUDE lz4frame.h HINTS /opt/homebrew/include REQUIRED)
        find_library(MEDICAL_LZ4_STATIC NAMES liblz4.a HINTS /opt/homebrew/lib REQUIRED)
        target_include_directories(aiverse_medical_core PRIVATE ${MEDICAL_LZ4_INCLUDE})
        target_link_libraries(aiverse_medical_core PRIVATE ${MEDICAL_LZ4_STATIC})
        target_compile_definitions(aiverse_medical_core PRIVATE AIVERSE_ROKOKO_LZ4=1)
        target_sources(aiverse_medical_core PRIVATE engine/gfx/metal/GfxMetal.mm)
        target_link_libraries(aiverse_medical_core PRIVATE "-framework Metal" "-framework Foundation" "-framework QuartzCore")
        target_compile_definitions(aiverse_medical_core PRIVATE AIVERSE_VOLUME_METAL=1)
    endif()
    target_include_directories(aiverse_medical_core PRIVATE ${CMAKE_CURRENT_BINARY_DIR})
    target_link_libraries(aiverse_medical_core PUBLIC aiverse_modeling aiverse_zstd_dec)
    add_library(aiverse_medical_sdk MODULE tools/medical-sdk/Plugin.cpp
        apps/editor/core/MedicalViewerOps.cpp apps/editor/core/AnatomyAtlasOps.cpp apps/editor/core/PreviewEncoding.cpp)
    target_link_libraries(aiverse_medical_sdk PRIVATE aiverse_medical_core)
    # The plugin owns its linked implementation. Older hosts may contain different
    # inline unit tables and STL template instantiations. Only the C ABI is shared.
    set_target_properties(aiverse_medical_sdk PROPERTIES CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN YES)
    if(APPLE)
        target_link_options(aiverse_medical_sdk PRIVATE "LINKER:-exported_symbol,_aiverseMedicalV1")
    elseif(UNIX AND NOT EMSCRIPTEN)
        target_link_options(aiverse_medical_sdk PRIVATE "LINKER:--exclude-libs,ALL" "LINKER:-Bsymbolic")
    endif()
    set_target_properties(aiverse_medical_sdk PROPERTIES PREFIX "" OUTPUT_NAME "medical" SUFFIX ".module")
    set(AIVERSE_MEDICAL_WEB_DIST "${CMAKE_SOURCE_DIR}/apps/studio-web/medical-dist" CACHE PATH "Standalone SDK web assets")
    if(Python3_Interpreter_FOUND)
        add_custom_target(medical_sdk_package
            COMMAND "${Python3_EXECUTABLE}" -B "${CMAKE_SOURCE_DIR}/tools/medical-sdk/package.py" build
                "$<TARGET_FILE:aiverse_medical_sdk>" "${AIVERSE_MEDICAL_WEB_DIST}" "${CMAKE_BINARY_DIR}/MedicalSDK.zip"
            DEPENDS aiverse_medical_sdk VERBATIM)
    endif()
    if(AIVERSE_BUILD_TESTS)
        add_executable(aiverse_hospital_test tests/modeling/hospital.cpp)
        target_link_libraries(aiverse_hospital_test PRIVATE aiverse_medical_core)
        add_test(NAME medical_hospital COMMAND aiverse_hospital_test)
        add_executable(aiverse_patient_test tests/modeling/patient.cpp)
        target_link_libraries(aiverse_patient_test PRIVATE aiverse_medical_core)
        add_test(NAME medical_patient COMMAND aiverse_patient_test)
        add_executable(aiverse_soft_body_test tests/modeling/soft_body.cpp)
        target_link_libraries(aiverse_soft_body_test PRIVATE aiverse_medical_core)
        add_test(NAME medical_soft_body COMMAND aiverse_soft_body_test)
        if(AIVERSE_PLATFORM STREQUAL "macos")
            add_test(NAME medical_soft_body_metal COMMAND aiverse_soft_body_test --metal)
        endif()
        add_executable(aiverse_medical_motion_test tests/modeling/medical_motion.cpp)
        target_link_libraries(aiverse_medical_motion_test PRIVATE aiverse_medical_core)
        add_test(NAME medical_motion COMMAND aiverse_medical_motion_test)
        add_executable(aiverse_anatomy_atlas_test tests/modeling/anatomy_atlas.cpp)
        target_link_libraries(aiverse_anatomy_atlas_test PRIVATE aiverse_medical_core aiverse_zstd_dec)
        add_test(NAME anatomy_atlas COMMAND aiverse_anatomy_atlas_test)
        add_executable(aiverse_vital_test tests/modeling/vital.cpp)
        target_link_libraries(aiverse_vital_test PRIVATE aiverse_medical_core aiverse_zstd_dec)
        add_test(NAME anatomy_vital COMMAND aiverse_vital_test)
        add_executable(aiverse_anatomy_rig_test tests/modeling/anatomy_rig.cpp)
        target_link_libraries(aiverse_anatomy_rig_test PRIVATE aiverse_medical_core aiverse_zstd_dec)
        add_test(NAME anatomy_rig COMMAND aiverse_anatomy_rig_test)
        add_executable(aiverse_anatomy_test tests/modeling/anatomy.cpp)
        target_link_libraries(aiverse_anatomy_test PRIVATE aiverse_medical_core aiverse_zstd_dec)
        add_test(NAME anatomy_catalog COMMAND aiverse_anatomy_test)
        add_executable(aiverse_volume_segmentation_test tests/modeling/volume_segmentation.cpp)
        target_link_libraries(aiverse_volume_segmentation_test PRIVATE aiverse_medical_core)
        add_test(NAME volume_segmentation COMMAND aiverse_volume_segmentation_test)

        add_executable(aiverse_volume_registration_test tests/modeling/volume_registration.cpp)
        target_link_libraries(aiverse_volume_registration_test PRIVATE aiverse_medical_core)
        add_test(NAME volume_registration COMMAND aiverse_volume_registration_test)

        add_executable(aiverse_volume_comparison_test tests/modeling/volume_comparison.cpp)
        target_link_libraries(aiverse_volume_comparison_test PRIVATE aiverse_medical_core)
        add_test(NAME volume_comparison COMMAND aiverse_volume_comparison_test)

        add_executable(aiverse_medical_import_test tests/modeling/medical_import.cpp)
        target_link_libraries(aiverse_medical_import_test PRIVATE aiverse_medical_core)
        add_test(NAME medical_import COMMAND aiverse_medical_import_test)

        add_executable(aiverse_volume_renderer_test tests/modeling/volume_renderer.cpp)
        target_link_libraries(aiverse_volume_renderer_test PRIVATE aiverse_medical_core)
        add_test(NAME volume_renderer COMMAND aiverse_volume_renderer_test)

    endif()
endif()

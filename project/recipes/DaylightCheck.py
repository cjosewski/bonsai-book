# Chapter 44: Chapter 43's daylight script as an IfcPatch recipe.

from logging import Logger

import ifcopenshell
import ifcopenshell.api.pset
import ifcopenshell.util.element as E
import ifcpatch


class Patcher(ifcpatch.BasePatcher):
    def __init__(self, file: ifcopenshell.file, logger: Logger, target: float = 0.1):
        """Record each space's window-to-floor ratio in KMU_Daylight.

        For every space, adds up the frame size of the windows on its storey,
        divides by the space's net floor area, and writes the result to the
        KMU_Daylight property set. Running it again updates the values.

        :param target: The smallest acceptable ratio of window area to floor
            area, from 0 to 1. Sets MeetsTarget.

        Example:

        .. code:: python

            ifcpatch.execute({"input": "model.ifc", "file": model, "recipe": "DaylightCheck", "arguments": [0.1]})
        """
        super().__init__(file, logger)
        self.target = float(target)

    def patch(self) -> None:
        for space in self.file.by_type("IfcSpace"):
            storey = E.get_aggregate(space)
            floor_area = E.get_pset(space, "Qto_SpaceBaseQuantities", "NetFloorArea")
            if not storey or not floor_area:
                self.logger.warning("Skipped %s: no storey or no floor area", space.Name)
                continue
            windows = [e for e in E.get_contained(storey) if e.is_a("IfcWindow")]
            window_area = sum(w.OverallWidth * w.OverallHeight for w in windows)
            ratio = window_area / floor_area

            pset = E.get_pset(space, "KMU_Daylight")
            if pset:
                pset = self.file.by_id(pset["id"])
            else:
                pset = ifcopenshell.api.pset.add_pset(self.file, product=space, name="KMU_Daylight")
            ifcopenshell.api.pset.edit_pset(
                self.file,
                pset=pset,
                properties={
                    "WindowArea": round(window_area, 2),
                    "WindowToFloorRatio": round(ratio, 3),
                    "MeetsTarget": ratio >= self.target,
                },
            )
            self.logger.info("%s: %.1f%% (target %.0f%%)", space.Name, ratio * 100, self.target * 100)

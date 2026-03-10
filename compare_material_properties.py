class INPMaterialComparator:
    def __init__(self, material_1, material_2):
        self.material_1 = material_1
        self.material_2 = material_2

    def compare_properties(self):
        differences = {}
        for prop in self.material_1:
            if prop in self.material_2:
                if self.material_1[prop] != self.material_2[prop]:
                    differences[prop] = {'material_1': self.material_1[prop], 'material_2': self.material_2[prop]}
        return differences

# Example usage:
material_a = {'density': 1.2, 'hardness': 5.5}
material_b = {'density': 1.2, 'hardness': 6.0}
comparator = INPMaterialComparator(material_a, material_b)
print(comparator.compare_properties())
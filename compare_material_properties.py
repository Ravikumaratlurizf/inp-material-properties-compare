class INPMaterialComparator:
    """Compare properties between two material dictionaries."""
    
    def __init__(self, material_1, material_2):
        """Initialize with two material property dictionaries."""
        if not isinstance(material_1, dict) or not isinstance(material_2, dict):
            raise TypeError("Materials must be dictionaries")
        self.material_1 = material_1
        self.material_2 = material_2

    def compare_properties(self):
        """Compare properties and return differences and unique properties."""
        differences = {}
        
        # Check for different values in common properties
        for prop in self.material_1:
            if prop in self.material_2:
                if self.material_1[prop] != self.material_2[prop]:
                    differences[prop] = {
                        'material_1': self.material_1[prop],
                        'material_2': self.material_2[prop]
                    }
        
        # Check for properties unique to each material
        differences['unique_to_material_1'] = set(self.material_1.keys()) - set(self.material_2.keys())
        differences['unique_to_material_2'] = set(self.material_2.keys()) - set(self.material_1.keys())
        
        return differences

# Example usage:
material_a = {'density': 1.2, 'hardness': 5.5}
material_b = {'density': 1.2, 'hardness': 6.0}
comparator = INPMaterialComparator(material_a, material_b)
print(comparator.compare_properties())

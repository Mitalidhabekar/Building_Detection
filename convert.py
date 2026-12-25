import os
import xml.etree.ElementTree as ET

xml_folder = "labels_xml"
output_folder = "yolo_labels"

os.makedirs(output_folder, exist_ok=True)

classes = ["1"]

for xml_file in os.listdir(xml_folder):

    if xml_file.endswith(".xml"):

        tree = ET.parse(os.path.join(xml_folder, xml_file))
        root = tree.getroot()

        size = root.find("size")

        width = int(size.find("width").text)
        height = int(size.find("height").text)

        yolo_data = []

        for obj in root.findall("object"):

            class_name = obj.find("name").text

            if class_name not in classes:
                continue

            class_id = classes.index(class_name)

            xmlbox = obj.find("bndbox")

            xmin = float(xmlbox.find("xmin").text)
            xmax = float(xmlbox.find("xmax").text)
            ymin = float(xmlbox.find("ymin").text)
            ymax = float(xmlbox.find("ymax").text)
            x_center = ((xmin + xmax) / 2) / width
            y_center = ((ymin + ymax) / 2) / height

            box_width = (xmax - xmin) / width
            box_height = (ymax - ymin) / height

            yolo_data.append(
                f"{class_id} {x_center} {y_center} {box_width} {box_height}"
            )

        txt_file = os.path.join(
            output_folder,
            xml_file.replace(".xml", ".txt")
        )

        with open(txt_file, "w") as f:
            f.write("\n".join(yolo_data))

print("Conversion Complete!")
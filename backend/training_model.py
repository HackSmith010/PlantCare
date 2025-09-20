import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers , models
import json

DATA_DIR = "./data/PlantVillage"
IMG_SIZE = (224,224)
BATCH_SIZE =    32
EPOCHS = 15
MODEL_PATH = "./models/plant_disease_model.keras"
AUTOTUNE = tf.data.AUTOTUNE

print("Loading dataset...")

train_set = keras.utils.image_dataset_from_directory(
    DATA_DIR,
    validation_split=0.2,
    subset="training",
    seed=42,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
)

val_set = keras.utils.image_dataset_from_directory(
    DATA_DIR,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
)

class_names = train_set.class_names
num_classes = len(class_names)
print(f"Found {num_classes} classes")

normalization_layer = layers.Rescaling(1.0/255)
train_set = train_set.map(lambda x,y:(normalization_layer(x),y))
val_set = val_set.map(lambda x,y:(normalization_layer(x),y))

train_set = train_set.prefetch(buffer_size=AUTOTUNE)
val_set = val_set.prefetch(buffer_size=AUTOTUNE)


base_model = keras.applications.MobileNetV2(
    input_shape=IMG_SIZE+(3,),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(0.3),
    layers.Dense(num_classes,activation="softmax")
])

model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.0001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

checkpoint_cb = keras.callbacks.ModelCheckpoint(
    MODEL_PATH,save_best_only=True
)

early_stop_cb = keras.callbacks.EarlyStopping(
    patience=5,
    restore_best_weights=True
)

print("Starting Training the Dataset..")

history = model.fit(
    train_set,
    validation_data=val_set,
    epochs=EPOCHS,
    callbacks=[checkpoint_cb , early_stop_cb]
)

model.save(MODEL_PATH)
print("Training Completed ...")

with open("./models/class_names.json","w") as f:
    json.dump(class_names,f)

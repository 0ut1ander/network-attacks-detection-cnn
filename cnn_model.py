from keras.optimizers import Adam
num_selected_features = train_X.shape[1]

# Create CNN model
opt = Adam(learning_rate=0.00001)
cnn_model = Sequential()
cnn_model.add(Conv1D(filters=32, kernel_size=3, activation='relu', input_shape=(num_selected_features, 1)))
cnn_model.add(MaxPooling1D(pool_size=2))
cnn_model.add(Conv1D(filters=64, kernel_size=3, activation='relu'))
cnn_model.add(MaxPooling1D(pool_size=2))
cnn_model.add(Flatten())
cnn_model.add(Dense(32, activation='relu'))
cnn_model.add(Dense(4, activation='softmax'))

cnn_model.compile(optimizer=opt, loss='categorical_crossentropy', metrics=['accuracy'])
cnn_model.summary()


# Train CNN model
history_cnn = cnn_model.fit(train_X, train_yy, epochs=18, batch_size=64, validation_split=0.2)


# Evaluate CNN model
test_loss_cnn, test_accuracy_cnn = cnn_model.evaluate(test_X, test_yy)
print(f'CNN Test Accuracy: {test_accuracy_cnn}')
# My CAR CONFIG 

# This file is read by your car application's manage.py script to change the car
# performance

# If desired, all config overrides can be specified here. 
# The update operation will not touch this file.
# ""
import os

# #VEHICLE
# DRIVE_LOOP_HZ = 20      # the vehicle loop will pause if faster than this speed.
# MAX_LOOPS = None        # the vehicle loop can abort after this many iterations, when given a positive integer.'
# #CAMERA
CAMERA_TYPE = "OAKD"
CAMERA_INDEX = 0
   # (PICAM|WEBCAM|CVCAM|CSIC|V4L|D435|MOCK|IMAGE_LIST)
IMAGE_W = 160
IMAGE_H = 120
IMAGE_DEPTH = 3         # default RGB=3, make 1 for mono
# CAMERA_FRAMERATE = DRIVE_LOOP_HZ
# CAMERA_VFLIP = False
 

# CAMERA_HFLIP = False
# CAMERA_INDEX = 0  # used for 'WEBCAM' and 'CVCAM' when there is more than one camera connected 
# # For CSIC camera - If the camera is mounted in a rotated position, changing the below parameter will correct the output frame orientation
# CSIC_CAM_GSTREAMER_FLIP_PARM = 0 # (0 => none , 4 => Flip horizontally, 6 => Flip vertically)
# BGR2RGB = False  # true to convert from BRG format to RGB format; requires opencv
# SHOW_PILOT_IMAGE = False  # show the image used to do the inference when in autopilot mode
# 
 # For IMAGE_LIST camera
 # PATH_MASK = "~/mycar/data/tub_1_20-03-12/*.jpg"
 
DRIVE_TRAIN_TYPE = "VESC" 
VESC_MAX_SPEED_PERCENT =.5## Max speed as a percent of actual max speed 
VESC_SERIAL_PORT= "/dev/serial/by-id/usb-STMicroelectronics_ChibiOS_RT_Virtual_COM_Port_304-if00" ## check this val with ls /dev/tty* 

VESC_HAS_SENSOR= True
VESC_START_HEARTBEAT= True 
VESC_BAUDRATE= 115200 
VESC_TIMEOUT= 0.05 
# VESC_STEERING_SCALE = .5
# VESC_STEERING_OFFSET = .0
DONKEY_GYM = False

STEERING_CHANNEL = 1           #channel on the 9685 pwm board 0-15
STEERING_LEFT_PWM = 290        #pwm value for full left steering
STEERING_RIGHT_PWM = 490        #pwm value for full right steering

#THROTTLE
THROTTLE_CHANNEL = 2            #channel on the 9685 pwm board 0-15
THROTTLE_FORWARD_PWM = 490      #pwm value for max forward throttle
THROTTLE_STOPPED_PWM = 380      #pwm value for no movement
THROTTLE_REVERSE_PWM = 300      #pwm value for max reverse throttle

USE_JOYSTICK_AS_DEFAULT = True 
JOYSTICK_DEADZONE = 0.01 
# JOYSTICK_MAX_THROTTLE = 1

# #VESC controller, primarily need to change VESC_SERIAL_PORT  and VESC_MAX_SPEED_PERCENT
# VESC_MAX_SPEED_PERCENT =.2  # Max speed as a percent of the actual speed
# VESC_SERIAL_PORT= "/dev/ttyACM0" # Serial device to use for communication. Can check with ls /dev/tty*
# VESC_HAS_SENSOR= True # Whether or not the bldc motor is using a hall effect sensor
# VESC_START_HEARTBEAT= True # Whether or not to automatically start the heartbeat thread that will keep commands alive.
# VESC_BAUDRATE= 115200 # baudrate for the serial communication. Shouldn't need to change this.
# VESC_TIMEOUT= 0.05 # timeout for the serial communication
# VESC_STEERING_SCALE= 0.5 # VESC accepts steering inputs from 0 to 1. Joystick is usually -1 to 1. This changes it to -0.5 to 0.5
# VESC_STEERING_OFFSET = 0.5 # VESC accepts steering inputs from 0 to 1. Coupled with above change we move Joystick to 0 to 1
# 
# #ODOMETRY
HAVE_ODOM = False                   # Do you have an odometer/encoder 

# # TFMINI
# HAVE_TFMINI = False
# TFMINI_SERIAL_PORT = "/dev/serial0" # tfmini serial port, can be wired up or use usb/serial adapter
# 
# #TRAINING
# # The default AI framework to use. Choose from (tensorflow|pytorch)
DEFAULT_AI_FRAMEWORK = 'tensorflow'
# 
# # The DEFAULT_MODEL_TYPE will choose which model will be created at training
# # time. This chooses between different neural network designs. You can
# # override this setting by passing the command line parameter --type to the
# # python manage.py train and drive commands.
# # tensorflow models: (linear|categorical|tflite_linear|tensorrt_linear)
# # pytorch models: (resnet18)
DEFAULT_MODEL_TYPE = 'linear'
BATCH_SIZE = 128                #how many records to use when doing one pass of gradient decent. Use a smaller number if your gpu is running out of memory.
TRAIN_TEST_SPLIT = 0.8          #what percent of records to use for training. the remaining used for validation.
MAX_EPOCHS = 100                #how many times to visit all records of your data
SHOW_PLOT = True                #would you like to see a pop up display of final loss?
VERBOSE_TRAIN = True            #would you like to see a progress bar with text during training?
# USE_EARLY_STOP = True           #would you like to stop the training if we see it's not improving fit?
# EARLY_STOP_PATIENCE = 5         #how many epochs to wait before no improvement
# MIN_DELTA = .0005               #early stop will want this much loss change before calling it improved.
# PRINT_MODEL_SUMMARY = True      #print layers and weights to stdout
OPTIMIZER = None                #adam, sgd, rmsprop, etc.. None accepts default
LEARNING_RATE = 0.001           #only used when OPTIMIZER specified
# LEARNING_RATE_DECAY = 0.0       #only used when OPTIMIZER specified
# SEND_BEST_MODEL_TO_PI = False   #change to true to automatically send best model during training
CREATE_TF_LITE = True           # automatically create tflite model in training
# CREATE_TENSOR_RT = False        # automatically create tensorrt model in training
# 
# PRUNE_CNN = False               #This will remove weights from your model. The primary goal is to increase performance.
# PRUNE_PERCENT_TARGET = 75       # The desired percentage of pruning.
# PRUNE_PERCENT_PER_ITERATION = 20 # Percenge of pruning that is perform per iteration.
# PRUNE_VAL_LOSS_DEGRADATION_LIMIT = 0.2 # The max amout of validation loss that is permitted during pruning.
# PRUNE_EVAL_PERCENT_OF_DATASET = .05  # percent of dataset used to perform evaluation of model.
# 
# #
# # Augmentations and Transformations
# #
# # - Augmentations are changes to the image that are only applied during
# #   training and are applied randomly to create more variety in the data.
# #   Available augmentations are:
# #   - BRIGHTNESS  - modify the image brightness. See [albumentations](https://albumentations.ai/docs/api_reference/augmentations/transforms/#albumentations.augmentations.transforms.RandomBrightnessContrast)
# #   - BLUR        - blur the image. See [albumentations](https://albumentations.ai/docs/api_reference/augmentations/blur/transforms/#albumentations.augmentations.blur.transforms.Blur)
# #
# # - Transformations are changes to the image that apply both in
# #   training and at inference.  They are always applied and in
# #   the configured order.  Available image transformations are:
# #   - Apply a mask to the image:
# #     - 'CROP'      - apply rectangular mask to borders of image
# #     - 'TRAPEZE'   - apply a trapezoidal mask to image
# #   - Apply an enhancement to the image
# #     - 'CANNY'     - apply canny edge detection
# #     - 'BLUR'      - blur the image
# #   - resize the image
# #     - 'RESIZE'    - resize to given pixel width and height
# #     - 'SCALE'     - resize by given scale factor
# #   - change the color space of the image
# #     - 'RGB2BGR'   - change color model from RGB to BGR
# #     - 'BGR2RGB'   - change color model from BGR to RGB
# #     - 'RGB2HSV'   - change color model from RGB to HSV
# #     - 'HSV2RGB'   - change color model from HSV to RGB
# #     - 'BGR2HSV'   - change color model from BGR to HSV
# #     - 'HSV2BGR'   - change color model from HSV to BGR
# #     - 'RGB2GRAY'  - change color model from RGB to greyscale
# #     - 'BGR2GRAY'  - change color model from BGR to greyscale
# #     - 'HSV2GRAY'  - change color model from HSV to greyscale
# #     - 'GRAY2RGB'  - change color model from greyscale to RGB
# #     - 'GRAY2BGR'  - change color model from greyscale to BGR
# #
# # You can create custom tranformations and insert them into the pipeline.
# # - Use a tranformer label that beings with `CUSTOM`, like `CUSTOM_CROP`
# #   and add that to the TRANSFORMATIONS or POST_TRANFORMATIONS list.
# #   So for the custom crop example, that might look like this;
# #   `POST_TRANSFORMATIONS = ['CUSTOM_CROP']`
# # - Set configuration properties for the module and class that
# #   implement your custom transformation.
# #   - The module config will begin with the transformer label
# #     and end with `_MODULE`, like `CUSTOM_CROP_MODULE`.  It's value is
# #     the absolute file path to the python file that has the transformer
# #     class.  For instance, if you called the file
# #     `my_custom_transformer.py` and put in in the root of
# #     your `mycar` folder, next to `myconfig.py`, then you would add 
# #     the following to your myconfig.py file (keeping with the crop example);
# #     `CUSTOM_CROP_MODULE = "/home/pi/mycar/my_custom_transformer.py"`
# #     The actual path will depend on what OS you are using and what
# #     your user name is.
# #   - The class config will begin with the transformer label and end with `_CLASS`,
# #     like `CUSTOM_CROP_CLASS`.  So if your class is called `CustomCropTransformer`
# #     the you would add the following property to your `myconfig.py` file:
# #     `CUSTOM_CROP_CLASS = "CustomCropTransformer"`
# # - Your custom class' constructor will take in the Config object to
# #   it it's constructor.  So you can add whatever configuration properties
# #   you need to your myconfig.py, then read them in the constructor.
# #   You can name the properties anything you want, but it is good practice
# #   to prefix them with the custom tranformer label so they don't conflict
# #   with any other config and so it is way to see what they go with.
# #   For instance, in the custom crop example, we would want the border
# #   values, so that could look like;
# #   ```
# #   CUSTOM_CROP_TOP = 45    # rows to ignore on the top of the image
# #   CUSTOM_CROP_BOTTOM = 5  # rows ignore on the bottom of the image
# #   CUSTOM_CROP_RIGHT = 10  # pixels to ignore on the right of the image
# #   CUSTOM_CROP_LEFT = 10   # pixels to ignore on the left of the image
# #   ```
# # - Your custom class must have a `run` method that takes an image and
# #   returns an image.  It is in this method where you will implement your
# #   transformation logic.
# # - For example, a custom crop that did a blur after the crop might look like;
# #   ```
# #   from donkeycar.parts.cv import ImgCropMask, ImgSimpleBlur
# #
# #   class CustomCropTransformer:
# #       def __init__(self, config) -> None:
# #           self.top = config.CUSTOM_CROP_TOP
# #           self.bottom = config.CUSTOM_CROP_BOTTOM
# #           self.left = config.CUSTOM_CROP_LEFT
# #           self.right = config.CUSTOM_CROP_RIGHT
# #           self.crop = ImgCropMask(self.left, self.top, self.right, self.bottom)
# #           self.blur = ImgSimpleBlur()
# #
# #       def run(self, image):
# #           image = self.crop.run(image)
# #           return self.blur.run(image)
# #   ```
# #
# AUGMENTATIONS = []         # changes to image only applied in training to create
#                            # more variety in the data.
# TRANSFORMATIONS = []       # changes applied _before_ training augmentations,
#                            # such that augmentations are applied to the transformed image,
# POST_TRANSFORMATIONS = []  # transformations applied _after_ training augmentations,
#                            # such that changes are applied to the augmented image
# 
# # Settings for brightness and blur, use 'MULTIPLY' and/or 'BLUR' in
# # AUGMENTATIONS
# AUG_BRIGHTNESS_RANGE = 0.2  # this is interpreted as [-0.2, 0.2]
# AUG_BLUR_RANGE = (0, 3)
# 
# # "CROP" Transformation
# # Apply mask to borders of the image
# # defined by a rectangle.
# # If these crops values are too large, they will cause the stride values to
# # become negative and the model with not be valid.
# # # # # # # # # # # # # #
# # xxxxxxxxxxxxxxxxxxxxx #
# # xxxxxxxxxxxxxxxxxxxxx #
# # xx                 xx # top
# # xx                 xx #
# # xx                 xx #
# # xxxxxxxxxxxxxxxxxxxxx # bottom
# # xxxxxxxxxxxxxxxxxxxxx #
# # # # # # # # # # # # # #
# ROI_CROP_TOP = 45               # the number of rows of pixels to ignore on the top of the image
# ROI_CROP_BOTTOM = 0             # the number of rows of pixels to ignore on the bottom of the image
# ROI_CROP_RIGHT = 0              # the number of rows of pixels to ignore on the right of the image
# ROI_CROP_LEFT = 0               # the number of rows of pixels to ignore on the left of the image
# 
# # "TRAPEZE" tranformation
# # Apply mask to borders of image
# # defined by a trapezoid.
# # # # # # # # # # # # # # #
# # xxxxxxxxxxxxxxxxxxxxxxx #
# # xxxx ul     ur xxxxxxxx # min_y
# # xxx             xxxxxxx #
# # xx               xxxxxx #
# # x                 xxxxx #
# # ll                lr xx # max_y
# # # # # # # # # # # # # # #
# ROI_TRAPEZE_LL = 0
# ROI_TRAPEZE_LR = 160
# ROI_TRAPEZE_UL = 20
# ROI_TRAPEZE_UR = 140
# ROI_TRAPEZE_MIN_Y = 60
# ROI_TRAPEZE_MAX_Y = 120
# 
# # "CANNY" Canny Edge Detection tranformation
# CANNY_LOW_THRESHOLD = 60    # Canny edge detection low threshold value of intensity gradient
# CANNY_HIGH_THRESHOLD = 110  # Canny edge detection high threshold value of intensity gradient
# CANNY_APERTURE = 3          # Canny edge detect aperture in pixels, must be odd; choices=[3, 5, 7]
# 
# # "BLUR" transformation (not this is SEPARATE from the blur augmentation)
# BLUR_KERNEL = 5        # blur kernel horizontal size in pixels
# BLUR_KERNEL_Y = None   # blur kernel vertical size in pixels or None for square kernel
# BLUR_GAUSSIAN = True   # blur is gaussian if True, simple if False
# 
# # "RESIZE" transformation
# RESIZE_WIDTH = 160     # horizontal size in pixels
# RESIZE_HEIGHT = 120    # vertical size in pixels
# 
# # "SCALE" transformation]
# SCALE_WIDTH = 1.0      # horizontal scale factor
# SCALE_HEIGHT = None    # vertical scale factor or None to maintain aspect ratio
# 
# #Model transfer options
# #When copying weights during a model transfer operation, should we freeze a certain number of layers
# #to the incoming weights and not allow them to change during training?
# FREEZE_LAYERS = False               #default False will allow all layers to be modified by training
# NUM_LAST_LAYERS_TO_TRAIN = 7        #when freezing layers, how many layers from the last should be allowed to train?
# 
# #WEB CONTROL
WEB_CONTROL_PORT = int(os.getenv("WEB_CONTROL_PORT", 8887))  # which port to listen on when making a web controller
WEB_INIT_MODE = "user"              # which control mode to start in. one of user|local_angle|local. Setting local will start in ai mode'
# #JOYSTICK
# USE_JOYSTICK_AS_DEFAULT = True       #when starting the manage.py, when True, will not require a --js option to use the joystick
JOYSTICK_MAX_THROTTLE = 0.2         #this scalar is multiplied with the -1 to 1 throttle value to limit the maximum throttle. This can help if you drop the controller or just don't need the full speed available.
JOYSTICK_STEERING_SCALE = 1.0       #some people want a steering that is less sensitve. This scalar is multiplied with the steering -1 to 1. It can be negative to reverse dir.
AUTO_RECORD_ON_THROTTLE = False      #if true, we will record whenever throttle is not zero. if false, you must manually toggle recording with some other trigger. Usually circle button on joystick.
CONTROLLER_TYPE = 'xbox'            #(ps3|ps4|xbox|pigpio_rc|nimbus|wiiu|F710|rc3|MM1|custom) custom will run the my_joystick.py controller written by the `donkey createjs` command
USE_NETWORKED_JS = False            #should we listen for remote joystick control over the network?
NETWORK_JS_SERVER_IP = "192.168.0.1"         #when listening for network joystick control, which ip is serving this information
JOYSTICK_DEADZONE = 0.01            # when non zero, this is the smallest throttle before recording triggered.
JOYSTICK_THROTTLE_DIR = -1.0         # use -1.0 to flip forward/backward, use 1.0 to use joystick's natural forward/backward
USE_FPV = False                     # send camera data to FPV webserver
JOYSTICK_DEVICE_FILE = "/dev/input/by-id/usb-Logitech_Logitech_Cordless_RumblePad_2-joystick" # this is the unix file use to access the joystick.
# 
# #For the categorical model, this limits the upper bound of the learned throttle
# #it's very IMPORTANT that this value is matched from the training PC config.py and the robot.py
# #and ideally wouldn't change once set.
# MODEL_CATEGORICAL_MAX_THROTTLE_RANGE = 0.8
# 
# #RNN or 3D
# SEQUENCE_LENGTH = 3             #some models use a number of images over time. This controls how many.
# 
# 
# #RECORD OPTIONS
# RECORD_DURING_AI = False        #normally we do not record during ai mode. Set this to true to get image and steering records for your Ai. Be careful not to use them to train.
# AUTO_CREATE_NEW_TUB = False     #create a new tub (tub_YY_MM_DD) directory when recording or append records to data directory directly
# 
# #BEHAVIORS
# #When training the Behavioral Neural Network model, make a list of the behaviors,
# #Set the TRAIN_BEHAVIORS = True, and use the BEHAVIOR_LED_COLORS to give each behavior a color
TRAIN_BEHAVIORS = False
# BEHAVIOR_LIST = ['Left_Lane', "Right_Lane"]
# BEHAVIOR_LED_COLORS = [(0, 10, 0), (10, 0, 0)]  #RGB tuples 0-100 per chanel
# 
# #Localizer
# #The localizer is a neural network that can learn to predict its location on the track.
# #This is an experimental feature that needs more developement. But it can currently be used
# #to predict the segement of the course, where the course is divided into NUM_LOCATIONS segments.
TRAIN_LOCALIZER = False
# NUM_LOCATIONS = 10
# BUTTON_PRESS_NEW_TUB = False #when enabled, makes it easier to divide our data into one tub per track length if we make a new tub on each X button press.

# #publish camera over network
# #This is used to create a tcp service to publish the camera feed
# PUB_CAMERA_IMAGES = False
# 
# #When racing, to give the ai a boost, configure these values.
# AI_LAUNCH_DURATION = 0.0            # the ai will output throttle for this many seconds
# AI_LAUNCH_THROTTLE = 0.0            # the ai will output this throttle value
# AI_LAUNCH_ENABLE_BUTTON = 'R2'      # this keypress will enable this boost. It must be enabled before each use to prevent accidental trigger.
# AI_LAUNCH_KEEP_ENABLED = False      # when False ( default) you will need to hit the AI_LAUNCH_ENABLE_BUTTON for each use. This is safest. When this True, is active on each trip into "local" ai mode.
# 
# #Scale the output of the throttle of the ai pilot for all model types.
AI_THROTTLE_MULT = 0.6              # this multiplier will scale every throttle value for all output from NN models
# AI_STEERING_MULT = 1.5              # this multiplier will scale every steering value for all output from NN models 
# #Path following
# PATH_FILENAME = "donkey_path.pkl"   # the path will be saved to this filename
# PATH_SCALE = 5.0                    # the path display will be scaled by this factor in the web page
# PATH_OFFSET = (0, 0)                # 255, 255 is the center of the map. This offset controls where the origin is displayed.
# PATH_MIN_DIST = 0.3                 # after travelling this distance (m), save a path point
# PID_P = -10.0                       # proportional mult for PID path follower
# PID_I = 0.000                       # integral mult for PID path follower
# PID_D = -0.2                        # differential mult for PID path follower
# PID_THROTTLE = 0.2                  # constant throttle value during path following
# USE_CONSTANT_THROTTLE = False       # whether or not to use the constant throttle or variable throttle captured during path recording
# SAVE_PATH_BTN = "cross"             # joystick button to save path
# RESET_ORIGIN_BTN = "triangle"       # joystick button to press to move car back to origin
# 
#IMAGE_W = 320
#IMAGE_H = 240
#IMAGE_DEPTH = 3

# These three PID constants are crucial to the way the car drives. If you are tuning them
# start by setting the others zero and focus on first Kp, then Kd, and then Ki.
# PID_P = -0.01         # proportional mult for PID path follower
# PID_I = 0.000         # integral mult for PID path follower
# PID_D = -0.0001       # differential mult for PID path follower

OVERLAY_IMAGE = True  # True to draw computer vision overlay on camera image in web ui
                      # NOTE: this does not affect what is saved to the data
USE_LIDAR = False
HAVE_IMU = False


from donkeycar.parts.controller import Joystick, JoystickController


class MyJoystick(Joystick):
    #An interface to a physical joystick available at /dev/input/js0
    def __init__(self, *args, **kwargs):
        super(MyJoystick, self).__init__(*args, **kwargs)

            
        self.button_names = {
            0x100 : 'SA',
            0x101 : 'SD',
        }


        self.axis_names = {
            0x0 : 'steering',
            0x4 : 'acceleration',
        }



class MyJoystickController(JoystickController):
    #A Controller object that maps inputs to actions
    def __init__(self, *args, **kwargs):
        super(MyJoystickController, self).__init__(*args, **kwargs)


    def init_js(self):
        #attempt to init joystick
        try:
            self.js = MyJoystick(self.dev_fn)
            self.js.init()
        except FileNotFoundError:
            print(self.dev_fn, "not found.")
            self.js = None
        return self.js is not None


    def init_trigger_maps(self):
        #init set of mapping from buttons to function calls
            
        self.button_down_trigger_map = {
            'SA' : self.toggle_mode,
            'SD' : self.toggle_manual_recording,
        }


        self.axis_trigger_map = {
            'steering' : self.set_steering,
            'acceleration' : self.set_throttle,
        }


# 
# #PATHS
# CAR_PATH = PACKAGE_PATH = os.path.dirname(os.path.realpath(__file__))
# DATA_PATH = os.path.join(CAR_PATH, 'data')
# MODELS_PATH = os.path.join(CAR_PATH, 'models')
# 
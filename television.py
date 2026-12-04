class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        ''' sets the television variables to their default values '''
        self.__status = False
        self.__muted = False
        self.__volume = self.MIN_VOLUME
        self.__unmuted_volume = self.MIN_VOLUME
        self.__channel = self.MIN_CHANNEL

    def power(self) -> None:
        ''' turns the television on or off '''
        self.__status = not self.__status

    def mute(self) -> None:
        ''' mutes or unmutes the television '''
        if self.__status == True:
            if self.__muted:
                self.__volume = self.__unmuted_volume
                self.__muted = False
            else:
                self.__unmuted_volume = self.__volume
                self.__volume = self.MIN_VOLUME
                self.__muted = True

    def channel_up(self) -> None:
        ''' changes the channel up, if at max channel it then goes to the min channel '''
        if self.__status == True:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        ''' changes the channel down, if at min channel it then goes to the max channel '''
        if self.__status == True:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        ''' increases the volume up by 1, remains at value if at max value '''
        if self.__muted == True:
            self.__volume = self.__unmuted_volume
            self.__muted = False
        if self.__status == True:
            if self.__volume < self.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        ''' decreases the volume down by 1, remains at value if at min value '''
        if self.__muted == True:
            self.__volume = self.__unmuted_volume
            self.__muted = False
        if self.__status == True:
            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:  
        ''' returns the power status, the channel number, and the volume level of the television '''
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
local ram=emu.memType.snesWorkRam
local narrow=emu.read(0xb9368,emu.memType.snesPrgRom)==0
local f=assert(io.open([[@@WORK@@/contact-cpu-]]..tostring(narrow)..'.csv','w'))
local cases={{100,200},{255,255},{0,0},{1024,4090},{0xfff4,0xfff8}}
local i=0
local function write16(a,v)
 emu.write(a,v%256,ram);emu.write(a+1,math.floor(v/256),ram)
end
local function read16(a)
 return emu.read(a,ram)+256*emu.read(a+1,ram)
end
f:write('base_x,base_y,x_min,x_max,y_min,y_max,mode_ok\n')
emu.addMemoryCallback(function()
 i=i+1
 local c=cases[i]
 if not c then f:close();emu.stop(0);return end
 write16(0x800,c[1]);write16(0x804,c[2])
end,emu.callbackType.exec,0x179365)
emu.addMemoryCallback(function()
 local bx,by=table.unpack(cases[i])
 local left,right,top,bottom=read16(0x800),read16(0x802),read16(0x804),read16(0x806)
 local modeok=(emu.getState()['cpu.ps'] & 0x30)==0x20
 f:write(table.concat({bx,by,left,right,top,bottom,tostring(modeok)},',')..'\n')
 if left~=(bx+(narrow and 2 or 0))%65536 or right~=(bx+(narrow and 14 or 16))%65536
  or top~=(by+(narrow and 10 or 8))%65536 or bottom~=(by+32)%65536 or not modeok then
  f:close();emu.stop(1)
 end
end,emu.callbackType.exec,0x1793b5)

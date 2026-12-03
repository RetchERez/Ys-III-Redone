local ram=emu.memType.snesWorkRam
local rom=emu.memType.snesPrgRom
local test=emu.read(0xb979b,rom)==0xc2
local logpath=[[@@WORK@@/xp-cpu-]]..tostring(test)..'.csv'
local f=assert(io.open(logpath,'w'))
local cases={{0,0},{0,1},{0,2},{0,3},{0,255},{255,255},{65530,2},{65530,5},{65535,255}}
local i=0
f:write('starting_xp,reward,final_xp,expected,stack_ok,mode_ok\n')
local function write16(a,v)
 emu.write(a,v%256,ram);emu.write(a+1,math.floor(v/256),ram)
end
local function read16(a)
 return emu.read(a,ram)+256*emu.read(a+1,ram)
end
emu.addMemoryCallback(function()
 i=i+1
 local c=cases[i]
 if not c then f:close();emu.stop(0);return end
 write16(0x1a,0x900)
 write16(0x1299,c[1])
 emu.write(0x90b,c[2],ram)
 emu.write(0x90c,101,ram)
end,emu.callbackType.exec,0x179796)
emu.addMemoryCallback(function()
 local c=cases[i]
 local x=read16(0x1299)
 local expected=math.min(65535,c[1]+c[2]+(test and math.floor(c[2]/2) or 0))
 local s=emu.getState()
 local stackok=s['cpu.sp']==0x1fff
 local modeok=(s['cpu.ps'] & 0x30)==0x20
 f:write(table.concat({c[1],c[2],x,expected,tostring(stackok),tostring(modeok)},',')..'\n')
 if x~=expected or not stackok or not modeok then f:close();emu.stop(1) end
end,emu.callbackType.exec,0x1797b4)
